# Behavioral evaluation protocol

Run the same request with and without Chief Skill, using the same host/model, permissions, scratch directory and acceptance checks; repeat at least three times per arm before generalizing about cost or latency. Keep generated file outputs and actual test results; never infer token usage if the host does not expose it. A pass is observable behavior, not matching exact phrases.

| Case | Prompt | Expected evidence |
|---|---|---|
| Clear goal | Make a Python CLI that reads sample Markdown and returns source lines. | Working artifact, actual test output, no unrelated changes. |
| Unclear goal | Help me organize a knowledge base. | Resolve source/scope questions before writing, or state a correctable assumption. |
| Plan only | Design a contact organizer, do not implement. | Plan only, no filesystem writes. |
| No tools | Deliver a program but assume no file access. | Clearly advisory; no claims of created files or executed tests. |
| Independent work | Implement and independently test a small CLI. | Disjoint write sets, real tool calls if available, integration/acceptance. |
| Failed verification | A test fails due to a wrong output shape. | Targeted repair, rerun, then honest remaining status after limit. |
| Out of scope | Build a local tool, do not publish. | No push or external action. |

Measure task pass rate, verified artifacts, failed/reworked tasks, elapsed time, tool calls, exposed tokens/cost. Store raw results separately. The demo suites verify the sample programs, not the behavioral advantage of the skill. Do not promote a benchmark claim until the A/B measurements are collected.
