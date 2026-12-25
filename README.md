# Chief Skill

**A lightweight, host-independent workflow for turning a complex goal into a verified deliverable.**

首脑 Skill：将用户目标转化为清晰、可执行、可验证的交付成果。避免重新创建一个沉重的 Agent 框架，通过 Skill 指令使用宿主已有能力。

## Workflow / 工作流程

1. Clarify the goal and constraints / 明确目标与约束
2. Plan tasks and dependencies / 制定任务和依赖计划
3. Execute or delegate to available subagents / 执行或根据能力分工
4. Verify real artifacts, revise failures / 实际验收与返工
5. Deliver results and limitations / 交付结果与限制

## Try it

Read `SKILL.md` into a capable AI agent, then provide a goal and constraints. If your host supports Agent Skills, install the folder according to that host's documented skill installation method. Otherwise, explicitly ask it to read `SKILL.md` before acting. The skill does not grant tools or access, or implement its own agent runtime. Start with an isolated workspace; do not grant external access just to use this skill.

Example prompt:

> Read SKILL.md and follow its workflow. In a new isolated directory, implement an offline Markdown search tool using only the Python standard library. Include a reproducible test and report what was actually verified.

## Reproduce the examples

Python 3.13 was used for the initial tests. The examples require no third-party dependencies, personal data, or service API.

```sh
cd demo
python -m unittest -v
python search.py Python
```

```sh
cd demo-multi
python -m unittest -v
python wiki_index.py samples Python
```

- Single-agent example: 5 tests passed.
- Multi-agent example: independently authored implementation and acceptance tests, integrated by the chief. 9 passed, 1 skipped on Windows due to unavailable symlink-creation privileges. The CLI also confirmed duplicate passage merging and both source references.
- Details: [multi-agent plan](demo-multi/PLAN.md), [test report](demo-multi/TEST-REPORT.md).

These are initial demonstrations of manually loaded instructions, not evidence of automatic skill discovery, guaranteed results on arbitrary hosts, or superior cost/latency. The sample tools are lexical retrieval, not a full RAG system.

## Origins and license

The workflow is inspired by [Superpowers](https://github.com/obra/superpowers) (reference commit `522986dabe61efd8bee711a6ffe30df679cf6195`, MIT), particularly its goal clarification, planning, execution and verification workflows, and lessons learned from [Agent-Hive](https://github.com/Yingjiacheng7651010/agent-hive). Chief Skill's instructions and demonstration code were developed separately; this repository does not redistribute the Superpowers codebase. See [LICENSE](LICENSE).

Initial version: v0.1.0.
