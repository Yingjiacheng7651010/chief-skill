> **Project moved:** Chief Skill is now the Lite edition of [Agent-Hive](https://github.com/Yingjiacheng7651010/agent-hive). Both Lite and Full are maintained in that repository. This repository is preserved for historical releases; no original commits are deleted. See [Agent-Hive v0.3.0](https://github.com/Yingjiacheng7651010/agent-hive/releases/tag/v0.3.0).

# Chief Skill

**A portable chief-agent workflow for turning a complex goal into a verified deliverable.**

首脑 Skill：明确目标、安排任务、调度协作、验证结果、可靠交付。无需搭建独立 Agent 服务，也不依赖某一家模型。

## Install and invoke

The canonical skill lives in [`skills/chief-skill/`](skills/chief-skill/SKILL.md). The root `SKILL.md` is a compatibility mirror for manual readers. Copy the canonical folder intact so its references and UI metadata remain available.

### Project-local installation

```sh
python scripts/install_skill.py --host codex --project /path/to/project --dry-run
python scripts/install_skill.py --host codex --project /path/to/project
```

See the [host adapter guide](adapters/skill-hosts.md) for supported host IDs, paths and invocation syntax. The installer never changes global settings or overwrites an existing skill. For native plugin/extension packages, see [plugin adapters](adapters/plugins.md). No automatic hook execution, external API key or paid service is required by the skill itself.

Codex-capable hosts can use `$chief-skill`; other hosts use their native skill/command list where supported. If a host has no native skills, ask it to read the root `SKILL.md` and referenced files manually. After actual invocation the skill requests one short `Chief Skill | mode: ... | goal: ...` activation line. Native skill chips, dialogs, and status UI depend on the host; a chat line does not prove native installation.

## Core workflow

1. Clarify the actual outcome and constraints; ask only questions that change the solution.
2. Plan the smallest complete tasks, with dependencies, bounded write scopes and observable acceptance checks.
3. Execute directly or delegate to genuinely available subagents; respect plan-only requests and use advisory mode if tools are unavailable.
4. Verify actual artifacts and test output; repair specific failures without claiming skipped checks pass.
5. Deliver the result, how to use it and any unresolved limitation.

Example:

> Use Chief Skill. In an isolated folder, implement an offline Markdown search tool using only the Python standard library. Include runnable tests and report what was actually verified.

## Reproduce the example tests

The existing examples use synthetic data and Python 3.13 standard library. Run from the repository root:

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

Initial v0.1 manual invocation results: 5 single-agent tests passed; independent implementation and acceptance agents produced 9 passes, 1 skip (Windows symlink privilege not available). The CLI verified duplicate merging and both source references. See [plan](demo-multi/PLAN.md), [report](demo-multi/TEST-REPORT.md).

These tests verify example program behavior, not automatic discovery, relative efficiency, or success in every host. See [behavioral evaluation protocol](evals/README.md) for a repeatable A/B test design. No cost, speed, or token-saving claim is made without measurements.

## Origins and license

Inspired by [Superpowers](https://github.com/obra/superpowers) (reference commit `522986dabe61efd8bee711a6ffe30df679cf6195`) for staged coordination and [Ponytail](https://github.com/DietrichGebert/ponytail) for concise engineering rules, explicit scope and portable distribution. Chief Skill develops its own workflow based on [Agent-Hive](https://github.com/Yingjiacheng7651010/agent-hive) lessons; it does not redistribute either upstream codebase. MIT license, see [LICENSE](LICENSE).

v0.2.1: standardized skill package, project-local adapters for 13 host IDs, UI metadata, Codex and Claude Code plugin manifests, Gemini and Qwen extension manifests, and evaluation protocol. See [v0.2 validation record](evals/v0.2-validation.md) for exactly what was tested. Host runtime activation and live cross-host comparisons remain to be verified where noted.
