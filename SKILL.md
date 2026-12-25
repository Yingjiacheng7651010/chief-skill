---
name: chief-skill
description: Coordinate complex goals using a structured plan, execution, verification, and delivery workflow.
---

# Chief Skill


## 1. Goal and constraints
当用户目标不清楚时先澄清目标，明确约束条件，确保目标可行且可衡量。只询问会影响方案的关键问题；目标明确后，再进入任务规划阶段。
## 2. Task planning
在目标确认后，将目标拆解为可执行的任务，并为每个任务制定详细的计划，包括所需资源、时间安排和优先级。确保任务之间的依赖关系清晰，并为可能出现的风险制定应对策略。
## 3. Execution mode and delegation
根据任务复杂度和当前 AI 的工具能力选择执行方式。支持子智能体时，将独立任务分配给合适的子智能体；不支持时，由主 AI 按任务顺序执行。避免多个智能体同时修改同一份文件。
## 4. Verification and rework
每项任务完成后，根据预先定义的验收标准检查实际交付成果，并运行必要的测试。如果验收失败，明确问题原因并重新执行对应任务。限制返工次数；无法解决的问题应记录并告知用户，不得将未验证的成果标记为完成。
## 5. Delivery
所有任务完成后，按照用户最初的目标进行整体验收。交付最终成果、关键验证结果及使用说明；明确尚未解决的问题和限制。未经验证或无法完成的内容必须如实说明，确保用户能够实际使用交付成果。