# jacko-skills

一组给 AI agent 用的 skill，适用于 Claude Code 以及任何读取 `SKILL.md` 的客户端。每个目录是一份 skill，写清什么时候用、按什么步骤做。

这些 skill 来自日常使用，写法具体，方便 agent 直接照着做。

[English](README.en.md) | 中文

## Skill 一览

| Skill | 用在哪 |
| --- | --- |
| [`before-it-breaks`](before-it-breaks/SKILL.md) | 治未病、除患于未形：在失衡成形前固本、抓苗头、隔波及、断复发，也不给健旺之处乱加防线 |
| [`big-picture`](big-picture/SKILL.md) | 胸怀全局、抓主要矛盾：不被局部和眼前牵着走，从整体、长远与系统关联里判断主次与取舍 |
| [`code-craft`](code-craft/SKILL.md) | 写代码、改代码、做 review，让每次改动都把代码库收拾得更整洁 |
| [`doc-to-video-course`](doc-to-video-course/SKILL.md) | 把技术文档、论文、讲义做成带配音、字幕和课程首页的多集 1080p 视频课程 |
| [`experiment-design`](experiment-design/SKILL.md) | 设计、执行、评估实验：先找拉得开差距的工况，再立可证伪的命题、对齐对照、回填并攻击自己的证据 |
| [`humanizer`](humanizer/SKILL.md) | 去掉文字里的 AI 味，保留原意。第三方作品，见「许可」 |
| [`meet-the-reader`](meet-the-reader/SKILL.md) | 向人解释概念、汇报进展、写教程，先让人听懂，再按读者的起点讲深 |
| [`research-paper-writing`](research-paper-writing/SKILL.md) | 写论文、改论文、投稿前自查，按目标会议的品味组织叙事 |
| [`second-thought`](second-thought/SKILL.md) | 不顺着第一直觉和补丁惯性走到底：动手前多看一步，遇阻敢于掉头，交卷前站到自己的对面重审方案 |
| [`workspace-cleaner`](workspace-cleaner/SKILL.md) | 任务收尾时清掉临时文件和一次性产物，不留残余 |
| [`neverssh`](neverssh/SKILL.md) | 通过 NeverSSH 的 MCP 工具在远程主机上开发。由上游同步，见下 |

## 使用

把要用的目录整个复制进客户端的 skills 目录，然后重启客户端。

```sh
# macOS / Linux
cp -R code-craft ~/.claude/skills/
```

```powershell
# Windows PowerShell
Copy-Item -Recurse code-craft "$HOME\.claude\skills\"
```

复制目录，不要只复制 `SKILL.md`。带 `references/`、`scripts/`、`resources/` 这类子目录的 skill，少一层就跑不起来。

Claude Code 读 `~/.claude/skills/`；其他客户端的位置看它自己的文档。也可以放进项目下的 `.claude/skills/`，只在该项目里生效。

## 仓库约定

只用普通文件和真实目录，不用符号链接、子模块和构建产物，clone 下来就能用。Windows 上创建符号链接需要额外权限；子模块会让只想复制一个目录的人卡住。

## neverssh 的同步

`neverssh/` 来自 [NeverSSH](https://github.com/Jacko-John/NeverSSH/tree/main/skills/neverssh)，不要在本仓库编辑，修改请提到上游。

[`.github/workflows/sync-neverssh.yml`](.github/workflows/sync-neverssh.yml) 每天 03:17 UTC 从 NeverSSH 的 `main` 拉取 `skills/neverssh` 覆盖到这里，有变化就提交。也可以在 Actions 页面手动触发。克隆本仓库不会带入 NeverSSH 的源码。

## 定制服务

这些 skill 是自己工作里在用的东西，顺手开源。想把类似的东西落到具体业务上，可以找我们：

- Agent 定制：按你们现有的流程搭一套 agent 工作流，交付可运行的配置和交接文档。
- Skill 定制：把团队反复做的那件事写成一份 skill，方便维护，agent 执行得也稳。

在 [Issues](https://github.com/Jacko-John/jacko-skills/issues) 里说明需求即可。问题反馈和想法也走这里。

## 许可

本仓库采用 [MIT 许可](LICENSE)。可以自由使用、修改、分发，包括商用，保留版权声明即可。

`humanizer/` 是第三方作品，版权归 Siqi Chen，按它自己的 [MIT 许可](humanizer/LICENSE)分发。它的写作模式清单源自 Wikipedia 的 [Signs of AI writing](https://en.wikipedia.org/wiki/Wikipedia:Signs_of_AI_writing)，出处记在 skill 正文里。

`neverssh/` 从 NeverSSH 同步，跟随上游的许可安排。

## 态度

这不是请求，是底线：署名必须保留。

MIT 给了使用、修改、分发和商用的自由，我不在它之外另设条件。但把这里的 skill 原样或改个名字、抹掉出处，当成自己的作品上架卖，那不是借鉴，是侵权。

碰到一次，我就处理一次：向它上架的平台提交侵权投诉，并附上原始提交记录。
