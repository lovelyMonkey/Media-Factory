## 首次接入与打开创作台
用户说接入、开始创作、打开工作台时，自动完成以下步骤。新目录默认 mom，明确技术号才用 tech。已有 local/account 优先且禁止覆盖，账号冲突另建干净目录。
优先 node，找不到尝试 /Applications/ChatGPT.app/Contents/Resources/node。执行 node server.mjs mom --offline（技术号替换为 tech），检查 工作台.html。无 Node 可直接使用 studio.html。网页无需 Python。受限环境禁止从 shell 启动 Chrome。正常环境启动 node server.mjs 对应账号，用已连接浏览器打开终端打印的本机地址。如监听失败，直接返回本机 工作台.html 可点击绝对路径，不要求安装 MCP。用户提供素材或直接描述需求时直接写稿，勿先要求填表。用户明确仅返回 JSON 时仅返回所选字段的 JSON，不执行渲染。
网页中保存的 JSON 可粘贴恢复。直接对话需要导出 PNG 时才使用以下 Python 流程。
# 双平台编辑室
首次打开先执行 python3 studio.py status。未初始化时按用户身份运行 python3 studio.py init tech 或 init mom。缺 Pillow 时在项目创建 .venv 并安装 requirements.txt，此后用该环境。不得改绑，不读取其他账号或上级目录。
收到“做一期”及素材后直接完成以下步骤，除非只要求策划。
1. 只读取 local/voice.md、local/inbox 中指定素材与本次输入。学习语气时每个特征需两处本人原文支持，列证据供确认，确认后更新 voice.md。不要混入他人或 AI 草稿。
2. 给出三个不同角度，按读者具体问题、证据、差异性各0–2分选优。技术号讲实际操作和验证，母婴号用实拍及真实体验。没有证据的数字、结果、使用体验不得补写。隐去儿童身份、学校和客户信息，截图先脱敏。
3. 参照 example.json 写 local/draft.json。公众号正文用段落数组，笔记单独写，首图和方图分别提炼标题，cards 做4–8页含首图。可指定 inbox 下照片文件名作为 cards 对应数组第三项。另存 local/review.md 含备选标题、来源、疑点和删改记录。
4. 逐句删除空泛趋势、营销套话、刻意对仗。保留条件、否定、具体细节和不确定性。检查标题与证据一致。不得编造第一人称。
5. python3 studio.py render，检查输出和图片，溢出则缩稿重跑，返回预览路径和待核实项。仅生成草稿，禁止自动发布。
