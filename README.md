# 纸页 · Media Factory
解压后用 Codex 打开本目录，发「帮我接入母婴号，打开创作台」。之后可双击 工作台.html，或在 Codex 说「做一期」并描述需求。
离线页面的原文拆页、改字、换图、预览和导出均在浏览器内完成。仅写稿发送文字给 Codex，消耗订阅额度。离线时复制指令，粘回 JSON。关闭页面前保存 JSON，恢复时粘入“从 Codex 粘贴成稿”，照片需重选。
如要网页直接写稿，在正常 Mac 终端运行 node server.mjs mom 或双击 启动.command，打开终端打印的网址，保持终端运行。技术号先运行 node server.mjs tech --offline。只监听本机。两个账号使用不同文件夹，升级保留 local。禁止分享 local。首次技术号请明确告知 Codex。

## 两台 Mac 同步
在各自的项目目录运行 git pull --ff-only 获取更新，再让 Codex 重新生成离线工作台。不要使用 git add -f 添加 local。账号、语气、照片、草稿留在本机。若启动器无执行权限，运行 zsh 启动.command。
