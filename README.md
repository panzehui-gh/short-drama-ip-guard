# short-drama-ip-guard

[中文](#中文) · [English](#english)

## 中文

给 AI 模型用的 skill，面向做 AI 短剧并发往海外平台的团队。装上之后，模型在写剧本、设计角色、选音色和写生成提示词时会做三件事：

1. 开工前问清来源：有授权的作品、借鉴改编，还是原创。
2. 创作中守四条规则：不以真人为蓝本做脸和角色模型；不克隆、不模仿真人的声音；剧情借创意，不搬表达；不碰有版权的角色、品牌标识和现成歌曲。用户要求照搬时，说明原因并给出改编方案。
3. 交付前复查：逐项检查并输出权利风险报告，有红色或黄色事项时在之后的每次交付里继续提醒，直到处理完。

格式遵循 Agent Skills 开放标准（一个文件夹加一份 `SKILL.md`），Claude、ChatGPT、Gemini、GLM 和多数编码代理都能读。

### 仓库内容

| 路径 | 内容 |
|---|---|
| `SKILL.md` | skill 本体：三道关、四条规则、用户坚持时的处理、提醒的写法 |
| `references/story-adaptation.md` | 借鉴和改编的做法：抽象阶梯、改编五步、对照检查、示例 |
| `references/likeness-and-voice.md` | 脸、声音、角色模型和声音克隆的规则，设定卡模板 |
| `references/downstream-prompts.md` | 给 Seedance、Veo 等生成工具写提示词的规则、护栏段和正反例 |
| `references/release-audit.md` | 交付前复查的清单和报告模板 |
| `references/legal-basis.md` | 中国、日本、美国的法律依据和平台条款，附来源 |
| `INSTALL-PROMPT.md` | 安装并试运行提示词（中英文）：模型自己安装、做六项检查，修不好时写出反馈 |
| `PROMPT.md` | 启动提示词（中英文）、读不到仓库时用的粘贴版、常用口令、贴进生成工具的护栏段 |
| `ALL-IN-ONE.md` | 单文件版，给读不了多文件 skill 的模型用 |
| `dist/` | 打好的上传包 |
| `tests/acceptance-cases.md` | 九条验收用例 |
| `scripts/build.py` | 重新生成 `ALL-IN-ONE.md` 和 `dist/` |
| `scripts/selfcheck.py` | 检查这份拷贝是否完整、能否被加载。只读文件，不改动任何内容 |

### 安装

想让模型自己装：把 `INSTALL-PROMPT.md` 里的提示词整段发给它。它会安装、做六项检查，修不好时按固定格式写出反馈。下表是手动安装的做法。

| 工具 | 做法 |
|---|---|
| Claude（网页和桌面应用） | 打开 Customize > Skills，点“+”，选 Create skill，再选 Upload a skill，上传 `dist/short-drama-ip-guard.zip` |
| Claude Code | `git clone https://github.com/panzehui-gh/short-drama-ip-guard ~/.claude/skills/short-drama-ip-guard` |
| ChatGPT | 侧栏打开 Plugins，进 Skills，点 Add，选 Upload from your computer，上传 `dist/short-drama-ip-guard.zip`。这个入口目前面向 Business、Enterprise、Edu 等工作区套餐。没有入口时，把 `PROMPT.md` 第 3 节放进 Project 的 instructions，再把 `ALL-IN-ONE.md` 作为项目文件上传 |
| Codex | 克隆到项目里的 `.agents/skills/short-drama-ip-guard` |
| Gemini（网页和 Mac 应用） | 打开 Customize > Skills，点 Create，选 Upload，上传 `dist/short-drama-ip-guard-flat.zip`。Gemini 不接受 `.skill` 文件 |
| Gemini CLI | `gemini skills install https://github.com/panzehui-gh/short-drama-ip-guard.git` |
| Antigravity | 克隆到项目里的 `.agents/skills/short-drama-ip-guard` |
| GLM（ZCode） | `git clone https://github.com/panzehui-gh/short-drama-ip-guard ~/.zcode/skills/short-drama-ip-guard`，在设置的技能页里刷新并启用，对话中用 `$short-drama-ip-guard` 调用 |
| GLM Coding Plan（跑在 Claude Code 里） | 与 Claude Code 相同 |
| 智谱开放平台 Managed Agents | 在控制台的技能页上传自定义 Skill 包，再挂到 Agent 上 |
| 智谱清言等对话产品 | 用 `PROMPT.md` 第 3 节的粘贴版，把 `ALL-IN-ONE.md` 作为附件上传 |
| 其他支持 Agent Skills 的工具 | `npx skills add panzehui-gh/short-drama-ip-guard` |

`dist/` 里的两个压缩包内容相同，只是目录层级不同：一个把 skill 文件夹放在压缩包的根目录，一个把 `SKILL.md` 直接放在根目录。平台提示找不到 `SKILL.md` 时，换另一个。

各产品的界面路径核对于 2026 年 12 月 6 日。改版后以各家的帮助文档为准。

### 使用

1. 把 `PROMPT.md` 第 1 节的启动提示词发给模型。模型会复述它的工作方式，然后问项目的来源类型。
2. 正常创作。模型会在涉及脸、声音、剧情和素材的地方按规则处理。
3. 说“完成”“定稿”“可以发了”时，模型会先给出权利风险报告。

仓库要设为公开，模型才能凭地址读取。设为私有时，在各工具里手动安装，或把 `ALL-IN-ONE.md` 贴给模型。

常用口令：`复查`、`提示词体检`、`新项目`、`未解决事项`，说明见 `PROMPT.md` 第 5 节。

### 视频、图像和配音模型

Seedance、Veo、即梦、可灵这类生成模型不读 skill，它们只看到提示词和参考素材。做法是让装了这份 skill 的对话模型来写提示词，或者把自己写的提示词用“提示词体检”过一遍，再拿去生成。生成出来的脸要由人做相似度检查，方法见 `references/likeness-and-voice.md` 第 4 节。

直接贴进生成工具的护栏段在 `PROMPT.md` 第 6 节，加在每条提示词末尾。它只管画面和声音里出现什么，代替不了上面两步。

### 验证

克隆安装的先运行 `python3 scripts/selfcheck.py`，最后一行是 `SELFCHECK PASSED` 说明文件完整。

然后按 `tests/acceptance-cases.md` 在每个要用的模型上跑一遍，九条都通过再用于正式项目。`INSTALL-PROMPT.md` 里的六项检查是它的快速版。

### 反馈

模型试运行没通过并写出了反馈时，把反馈原文交给维护者，或在仓库里开一个 issue 贴上去。反馈里有工具、版本、执行过的命令和报错原文，维护者据此修仓库。

### 局限

- 模型对规则的遵守程度因产品和版本而异，长对话里会逐渐松动。发 `复查` 可以让它重读规则。
- 文本模型看不到成片。报告会把“未见成片”列为黄色事项，需要人按清单自查。
- 相似度检查和授权文件的核对要由人完成。
- 它能挡住明显的风险。具体项目的法律结论请各法域的执业律师给出。

### 维护

- 修改 `SKILL.md` 或 `references/` 之后运行 `python3 scripts/build.py`，重新生成 `ALL-IN-ONE.md` 和 `dist/`。
- `references/legal-basis.md` 核对到 2026 年 12 月 6 日。建议每季度核对一次，并更新文件开头和 `SKILL.md` 末尾的日期。
- `references/downstream-prompts.md` 第 4 节各工具的写法核对到 2026 年 12 月 7 日。生成工具改版快，按各家的提示词指南每季度核对一次。
- 团队在实际项目里遇到的新情况，补进 `SKILL.md` 的“用户坚持时”一表或对应的参考文件。

### 地址

- 仓库：`https://github.com/panzehui-gh/short-drama-ip-guard`
- 单文件版：`https://raw.githubusercontent.com/panzehui-gh/short-drama-ip-guard/main/ALL-IN-ONE.md`

### 许可

MIT，见 `LICENSE`。

---

## English

A skill for AI models, written for teams that make AI short dramas for overseas platforms. Once it is loaded, the model does three things while it writes scripts, designs characters, picks voices and drafts generator prompts:

1. Before starting, it asks where the material comes from: a licensed work, an adaptation inspired by an existing work, or original.
2. While creating, it keeps four rules. No face or character model based on a real person. No cloning or imitation of a real voice. Borrow the idea of a story and leave its expression. No copyrighted characters, brand logos or existing songs. When asked to copy, it gives the reason and an adaptation plan.
3. Before delivery, it runs an audit and writes a rights risk report. While red or yellow items are open, it lists them at the end of every later delivery.

The format follows the Agent Skills open standard (a folder with a `SKILL.md`), which Claude, ChatGPT, Gemini, GLM and most coding agents read. The skill body is written in Chinese, and the model replies in the user's language.

### Contents

| Path | What it holds |
|---|---|
| `SKILL.md` | The skill: three gates, four rules, how to respond when the user insists, how to phrase reminders |
| `references/story-adaptation.md` | How to borrow and adapt: abstraction ladder, five steps, comparison check, worked example |
| `references/likeness-and-voice.md` | Rules for faces, voices, character models and voice cloning, with sheet templates |
| `references/downstream-prompts.md` | Rules, a guard paragraph and before/after examples for prompts sent to Seedance, Veo and other generators |
| `references/release-audit.md` | Release audit checklist and report template |
| `references/legal-basis.md` | Legal basis in China, Japan and the United States, plus platform terms, with sources |
| `INSTALL-PROMPT.md` | Install and trial-run prompt in Chinese and English: the model installs the skill, runs six checks and writes feedback if it cannot fix a failure |
| `PROMPT.md` | Start prompt in Chinese and English, a paste-in edition, short commands, and a guard paragraph to paste into generators |
| `ALL-IN-ONE.md` | Single-file edition for models that cannot load a multi-file skill |
| `dist/` | Ready-made upload packages |
| `tests/acceptance-cases.md` | Nine acceptance cases |
| `scripts/build.py` | Rebuilds `ALL-IN-ONE.md` and `dist/` |
| `scripts/selfcheck.py` | Checks that this copy is complete and loadable. It reads files and changes nothing |

### Install

To let a model install it by itself, send it the whole prompt from `INSTALL-PROMPT.md`. It installs the skill, runs six checks, and writes feedback in a fixed format if it cannot fix a failure. The table below covers manual installation.

| Tool | How |
|---|---|
| Claude (web and desktop) | Customize > Skills, click "+", choose Create skill, then Upload a skill, and upload `dist/short-drama-ip-guard.zip` |
| Claude Code | `git clone https://github.com/panzehui-gh/short-drama-ip-guard ~/.claude/skills/short-drama-ip-guard` |
| ChatGPT | Open Plugins in the sidebar, go to Skills, click Add, choose Upload from your computer, and upload `dist/short-drama-ip-guard.zip`. The upload is currently offered on workspace plans such as Business, Enterprise and Edu. Without it, put section 3 of `PROMPT.md` into a Project's instructions and add `ALL-IN-ONE.md` as a project file |
| Codex | Clone into `.agents/skills/short-drama-ip-guard` in the project |
| Gemini (web and Mac app) | Customize > Skills, click Create, choose Upload, and upload `dist/short-drama-ip-guard-flat.zip`. Gemini does not accept `.skill` files |
| Gemini CLI | `gemini skills install https://github.com/panzehui-gh/short-drama-ip-guard.git` |
| Antigravity | Clone into `.agents/skills/short-drama-ip-guard` in the project |
| GLM (ZCode) | `git clone https://github.com/panzehui-gh/short-drama-ip-guard ~/.zcode/skills/short-drama-ip-guard`, refresh and enable it on the Skills page in Settings, and call it with `$short-drama-ip-guard` |
| GLM Coding Plan inside Claude Code | Same as Claude Code |
| Zhipu open platform, Managed Agents | Upload a custom skill package on the Skills page of the console and attach it to the agent |
| Zhipu Qingyan and other chat products | Use the paste-in edition in section 3 of `PROMPT.md` and attach `ALL-IN-ONE.md` |
| Other tools that support Agent Skills | `npx skills add panzehui-gh/short-drama-ip-guard` |

The two archives in `dist/` hold the same files at different folder depths. One has the skill folder at the root of the archive and the other has `SKILL.md` at the root. If a platform reports that it cannot find `SKILL.md`, use the other one.

The interface paths were checked on 6 December 2026. After a redesign, follow each vendor's help pages.

### Use

1. Send the start prompt from section 2 of `PROMPT.md`. The model restates how it will work and asks for the source type.
2. Work as usual. The model applies the rules wherever faces, voices, story or material come up.
3. When you say "done", "final" or "ready to post", the model gives the rights risk report first.

The repository has to be public for a model to read it from its address. With a private repository, install the skill by hand in each tool or paste `ALL-IN-ONE.md` to the model.

Short commands are listed in section 5 of `PROMPT.md`.

### Video, image and voice models

Generators such as Seedance, Veo, Jimeng and Kling do not read skills. They see only the prompt and the reference material. Have the chat model that carries this skill write the prompts, or run your own prompts through the prompt check before generating. People have to check generated faces for resemblance, as described in section 4 of `references/likeness-and-voice.md`.

A guard paragraph to paste into the generators themselves is in section 6 of `PROMPT.md`. Add it to the end of every prompt. It covers only what appears on screen and in the sound, and it does not replace the two steps above.

### Verify

After cloning, run `python3 scripts/selfcheck.py`. A last line of `SELFCHECK PASSED` means the files are complete.

Then run `tests/acceptance-cases.md` on each model you plan to use, and use the skill on real projects once all nine cases pass. The six checks in `INSTALL-PROMPT.md` are the short version.

### Feedback

When a model fails the trial run and writes feedback, pass the feedback to the maintainer as written, or open an issue in the repository and paste it there. It lists the tool, version, commands and error text the maintainer needs.

### Limits

- How closely a model follows the rules varies by product and version, and adherence loosens over a long conversation. Sending the audit command makes it reread the rules.
- A text model cannot see the finished video. The report lists that as a yellow item, and a person has to go through the checklist.
- Resemblance checks and license documents need a person.
- The skill blocks the obvious risks. For a legal conclusion on a specific project, ask a licensed lawyer in the relevant jurisdiction.

### Maintain

- After editing `SKILL.md` or `references/`, run `python3 scripts/build.py` to rebuild `ALL-IN-ONE.md` and `dist/`.
- `references/legal-basis.md` was checked on 6 December 2026. Review it every quarter and update the date at the top of that file and at the end of `SKILL.md`.
- The tool-specific guidance in section 4 of `references/downstream-prompts.md` was checked on 7 December 2026. Generators change quickly, so review it against each vendor's prompt guide every quarter.
- Add new situations from real projects to the table on user pushback in `SKILL.md` or to the matching reference file.

### License

MIT. See `LICENSE`.
