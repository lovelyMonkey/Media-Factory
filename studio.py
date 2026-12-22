import sys,json,html,datetime,shutil
from pathlib import Path
root=Path(__file__).resolve().parent
p=root/'local'
cmd=sys.argv[1]
if cmd=='init':
    a=sys.argv[2]
    if a not in ('tech','mom'): sys.exit('tech / mom')
    p.mkdir(mode=0o700)
    (p/'account').write_text(a)
    (p/'inbox').mkdir()
    (p/'voice.md').write_text('从一个具体问题开始，展示操作、结果和局限。' if a=='tech' else '从生活场景开始，写观察到的细节和个人取舍。')
    shutil.copy(root/'example.json',p/'draft.json')
if not (p/'account').exists(): sys.exit('未绑定，请 init tech 或 init mom')
a=(p/'account').read_text()
print(a)
if cmd!='render': sys.exit()
from PIL import Image,ImageDraw,ImageFont,ImageOps
d=json.loads((p/'draft.json').read_text())
o=p/datetime.datetime.now().strftime('%Y%m%d-%H%M%S-%f')
o.mkdir()
bg,ink,accent,label=('#eef3ff','#102143','#1649e8','WEB   /   FIELD NOTES') if a=='tech' else ('#fff8ed','#402f28','#975335','FAMILY   /   NOTES')
def paint(name,w,h,title,body='',photo=None):
    im=Image.new('RGB',(w,h),bg)
    g=ImageDraw.Draw(im)
    def line(s,y,size,color):
        f=ImageFont.truetype('/System/Library/Fonts/STHeiti Medium.ttc',size)
        for row in s.split('\n'):
            t=''
            for c in row:
                if g.textlength(t+c,font=f)>w-160:
                    g.text((80,y),t,font=f,fill=color);y+=int(size*1.4);t=''
                t+=c
            g.text((80,y),t,font=f,fill=color);y+=int(size*1.4)
        return y
    line(label,50,32,accent)
    g.rectangle((80,120,w-80,127),fill=accent)
    y=180 if h!=w else 390
    if photo:
        path=(p/'inbox'/photo).resolve()
        if path.parent!=(p/'inbox').resolve(): raise ValueError('照片路径')
        pic=ImageOps.exif_transpose(Image.open(path)).convert('RGB')
        pic.thumbnail((w-160,580));im.paste(pic,((w-pic.width)//2,y));y+=pic.height+35
    y=line(title,y,88 if h!=w else 108,ink)
    if body:y=line(body,y+45,48,ink)
    if y>h-90: raise ValueError(name+' 内容过长')
    line(name.upper(),h-74,28,accent)
    im.save(o/(name+'.png'))
paint('cover',1680,720,d['title'])
paint('share',1080,1080,d['square'])
for i,c in enumerate(d['cards'],1):paint('%02d'%i,1080,1440,*c)
e=html.escape
article=''.join('<p style="font-size:17px;line-height:1.85;margin:20px 0">'+e(t)+'</p>' for t in d['article'])
(o/'wechat.html').write_text('<meta charset=utf-8><section style="max-width:680px;margin:auto">'+article+'</section>')
(o/'note.txt').write_text(d['headline']+'\n\n'+d['note'])
(o/'index.html').write_text('<meta charset=utf-8><body style="max-width:850px;margin:auto"><h1>'+e(d['title'])+'</h1>'+article+'<hr><h2>'+e(d['headline'])+'</h2><p>'+e(d['note'])+'</p>'+''.join('<img style="width:47%;margin:1%" src="'+f.name+'">' for f in sorted(o.glob('*.png'))))
shutil.copy(p/'draft.json',o)
print(o/'index.html')
