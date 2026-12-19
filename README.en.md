# jacko-skills

Skills for AI agents, written for Claude Code and any client that reads `SKILL.md`. Each directory is one skill: when to use it, how to do the job step by step, and when to leave it alone.

They come out of everyday use and are written concretely, so an agent can act on them directly.

[中文](README.md) | English

## Skills

| Skill | Use it when |
| --- | --- |
| [`before-it-breaks`](before-it-breaks/SKILL.md) | Preventing trouble before it breaks: strengthen foundations, catch early signals, contain spread, stop relapse, and leave healthy parts alone |
| [`big-picture`](big-picture/SKILL.md) | Stepping back from local, short-term noise to see the whole system, long-term trajectory, and the principal contradiction worth solving first |
| [`code-craft`](code-craft/SKILL.md) | Writing, changing, or reviewing code: every change should leave the repository tidier than it found it |
| [`doc-to-video-course`](doc-to-video-course/SKILL.md) | Turning technical documents, papers, or lecture notes into a multi-episode 1080p video course with voiceover, subtitles, and a course hub |
| [`experiment-design`](experiment-design/SKILL.md) | Designing, running, and judging experiments: find conditions that separate the options, then state a falsifiable claim, align controls, and attack your own evidence |
| [`humanizer`](humanizer/SKILL.md) | Removing AI tells from prose without changing what it says. Third-party skill, see License |
| [`meet-the-reader`](meet-the-reader/SKILL.md) | Explaining concepts, reporting progress, or writing tutorials: make it understandable first, then adjust the depth for the reader in front of you |
| [`research-paper-writing`](research-paper-writing/SKILL.md) | Drafting, revising, and pre-submission checking a paper, organized around the taste of the target venue |
| [`second-thought`](second-thought/SKILL.md) | Resisting first-idea lock-in and patch inertia: question your assumptions before building, pivot when workarounds pile up, and review the result from the opposite side before shipping |
| [`workspace-cleaner`](workspace-cleaner/SKILL.md) | Cleaning up temp files and one-off artifacts when a task wraps up |
| [`neverssh`](neverssh/SKILL.md) | Working on remote hosts through the NeverSSH MCP tools. Synced from upstream, see below |

## Install

Copy the whole directory into your client's skills folder and restart the client.

```sh
# macOS / Linux
cp -R code-craft ~/.claude/skills/
```

```powershell
# Windows PowerShell
Copy-Item -Recurse code-craft "$HOME\.claude\skills\"
```

Copy the directory, not just `SKILL.md`. Skills that ship `references/`, `scripts/`, or `resources/` break without them.

Claude Code reads `~/.claude/skills/`. For other clients, check their docs. A directory under a project's `.claude/skills/` loads only in that project.

## Repository conventions

Plain files and real directories only: no symlinks, no submodules, no build output. Clone it and it works, including on Windows. Symlinks need extra privileges there, and submodules would stop people copying one directory.

## neverssh sync

`neverssh/` comes from [NeverSSH](https://github.com/Jacko-John/NeverSSH/tree/main/skills/neverssh). Do not edit it here; send changes upstream.

[`.github/workflows/sync-neverssh.yml`](.github/workflows/sync-neverssh.yml) pulls `skills/neverssh` from NeverSSH `main` every day at 03:17 UTC and commits when anything changed. You can also run it from the Actions tab. Cloning this repository does not bring in NeverSSH's source.

## Custom work

These skills come from our own work and are shared here. If you want something like this built into your process:

- Agent builds: an agent workflow that fits how your team already works, delivered as working configuration plus handover docs.
- Skill development: the task your team repeats, written as a maintainable skill your agent can run reliably.

Open an [issue](https://github.com/Jacko-John/jacko-skills/issues) with what you need. Bug reports and ideas go there too.

## License

MIT. Use, change, distribute, and sell it; keep the copyright notice.

`humanizer/` is third-party work by Siqi Chen, distributed under its own [MIT license](humanizer/LICENSE). Its list of patterns comes from Wikipedia's [Signs of AI writing](https://en.wikipedia.org/wiki/Wikipedia:Signs_of_AI_writing), credited in the skill itself.

`neverssh/` is synced from NeverSSH and follows that project's licensing.

## Stance

This is not a request. The credit stays.

MIT gives everyone the freedom to use, change, share, and sell; I add no conditions beyond it. But taking a skill from here, renaming it, stripping the credit, and listing it as your own work is infringement, not borrowing.

Each time I find one, I will file a copyright complaint with the hosting platform and attach the original commit history.
