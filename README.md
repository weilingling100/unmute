# Unmute · 第一阶段 MVP v1.0.1

更新内容见 `CHANGELOG.md`，测试结果见 `TEST-REPORT.md`。

为娜娜量身定制的美式英语口语训练网页应用。纯 HTML / CSS / JavaScript，无需构建工具、无需服务器端、不调用任何付费 API。

## 运行

应用使用 ES 模块，需要通过网址打开（直接双击 `index.html` 不能运行）。

- **本机试用（Mac）**：在 `unmute` 文件夹里运行 `python3 -m http.server 8000`，浏览器打开 `http://localhost:8000`。
- **长期使用（推荐）**：把整个文件夹放到 GitHub Pages、Netlify 或 Cloudflare Pages 这类免费静态托管上。必须是 https 网址，离线缓存和麦克风才能正常工作。
- **装到主屏幕**：在 iPhone / iPad 的 Safari 里打开网址 → 分享 → “添加到主屏幕”。Mac 的 Safari 可以用“文件 → 添加到程序坞”。之后断网也能打开。

## 三种能力模式

| 模式 | 需要 | 说明 |
| --- | --- | --- |
| 基础离线 | 麦克风（可选） | 录音、回放、自评。没有麦克风时出声说完后直接自评 |
| 语音识别 | 浏览器自带识别（通常需联网，免费） | 自动比对剧情信息点；识别失败自动退回回放 + 自评 |
| AI 智能 | 第三阶段 | 接口见 `js/ai.js`，第一版不启用 |

## 文件结构

```
index.html, manifest.webmanifest, sw.js   应用外壳、PWA、离线缓存
css/app.css                               样式（自动浅色 / 深色）
js/app.js        路由、页面、会话编排（四种模式）
js/store.js      事件日志、复习计算、合并（纯逻辑，可在 Node 中测试）
js/schema.js     内容包校验（纯逻辑）
js/data.js       数据访问层          js/db.js      IndexedDB
js/backup.js     导出 / 导入 / 快照    js/content.js 内容包加载
js/audio.js      录音与开口检测      js/speech.js  系统语音与语音识别
js/speak.js      通用“开口”组件、自评、先开口再继续   js/ai.js      AI 模式预留接口
js/lifecycle.js  离开 / 切换 / 后台时统一停止录音、识别、计时与播放
js/backupcheck.js 备份完整校验（纯逻辑）
js/engines/      reflex（3 秒反应，唯一计时）、sss（说—看—再说）、scene（剧情）、ear（Ear Lab）、diary、stuck
content/         内置内容包（JSON）
```

## 需要了解的限制

- **关键词辅助检测**：剧情里的自动勾选只根据语音识别文字里的关键词，不判断说法是否正确或得体。否定的说法不会被自动勾选，并会提示确认；最终以你的确认为准。
- **实测与估算**：开口时间只统计麦克风开口检测实际测到的部分。没有麦克风时只记录练习用时，不计入开口统计。
- **复习算法**：目前是简化的间隔复习，尚未实现完整 FSRS。复习状态由全部练习记录重新计算，以后可以直接换成 FSRS，不需要迁移数据。

## 添加内容（不需要改代码）

两种方式：

1. 在应用的“设置 → 数据与内容”里导入 JSON 文件，或直接粘贴 JSON。导入前会校验并预览。
2. 把 JSON 文件放进 `content/`，并把文件名加到 `content/manifest.json`。

规则：每个包有 `id`、`type`、`version`、`title`；每条内容有永久 `id`，学习记录挂在 id 上。同一个包的新版本 `version` 更大即可覆盖旧版本，进度不会丢失。

### 四种内容包

**reflex**（3 秒反应）：`kind` 为 `respond`（对方说 `say`，你回应）或 `express`（给中文 `intent_zh`，你用英语说）。

```json
{ "id": "r.teach.03", "domain": "teacher", "kind": "respond", "say": "Can I leave early today?",
  "answers": [ { "tone": "通融", "text": "Sure, just catch up on the notes later." } ] }
```

**intent**（说—看—再说）：一个意图 + 至少 2 个关系 / 场合版本。

```json
{ "id": "i.remind", "domain": "work", "intent_zh": "提醒对方截止日期", "context_zh": "…",
  "versions": [ { "to": "院长", "tone": "formal", "text": "…", "note_zh": "…" }, { "to": "学生", "tone": "firm", "text": "…" } ] }
```

**ear**（Ear Lab）：`source` 标明素材来源：`tts`（普通 TTS）、`studio`（高质量示范音频）、`natural`（真实自然语流）。后两种必须提供 `audio` 文件地址（可把音频放进 `content/audio/`）。`readings` 写出多种合理解读及线索。

**scene**（剧情）：节点只写对方的台词 `line`、你的任务 `task_zh`、必须说到的信息点 `must`（每个信息点给出可接受的关键词 `any`），用 `branches` / `else` 决定走向。**不允许出现选项**（`choices` / `options` 会被校验拒绝）。可选 `subtext` 提供多种解读，不使用好感度数值。

```json
"n2": { "speaker": "marta", "line": "…", "task_zh": "…",
  "must": [ { "key": "fact", "label_zh": "提到确认邮件", "any": ["confirmation", "email"] } ],
  "versions": [ { "tone": "礼貌坚定", "text": "…" } ],
  "branches": [ { "when": ["fact"], "goto": "n3a" } ], "else": "n3b" }
```

完整示例见 `content/` 中的内置包。让 Claude 生成新内容包时，把这一节和一个内置包发给它作为格式参考即可。

## 数据安全

- 所有学习数据保存在浏览器 IndexedDB 中，和程序文件分开；更新网页不会触碰数据。
- 每次练习结束自动保存快照（最近 7 份，不含录音）；导入前也会自动快照。
- **导出**：设置 → 数据与内容 → 导出备份文件（可选包含声音日记录音）。iPhone / iPad 上通过分享菜单存到“文件”或 iCloud Drive。
- **导入**：先完整校验（记录、字段类型、内容包、录音 Base64），任何错误都会整体拒绝；通过后预览，再选择“合并”或“恢复（覆盖）”。写入在一个事务里完成，失败时数据保持不变。录音只会新增，不会因导入而被删除。合并时保留两台设备的每一条独立练习记录并按 id 去重，复习进度由全部记录重新计算，不会按“最新修改时间”覆盖另一台设备的练习。
- 备份文件带 `schemaVersion`，以后版本会自动迁移旧格式。

## 测试

- 逻辑测试：`node tests/logic.test.mjs`
- 浏览器回归（需要 Python Playwright）：先在项目文件夹运行 `python3 -m http.server 8765`，再运行 `python3 tests/browser-regress.py`
