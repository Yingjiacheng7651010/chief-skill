# Work plan and evidence

Use this only when a complex request benefits from durable task state. Store it in the user's approved workspace. Do not create or update a plan just to produce status text.

Record the goal, constraints, assumptions, tools available, and final acceptance criteria. Use a table for tasks:

| ID | Goal | Depends on | Owner | Allowed write scope | Artifact | Acceptance check | Status | Evidence |
|---|---|---|---|---|---|---|---|---|
| A | implement search | none | implementer | search.py | search.py | CLI emits JSON results | pending | |
| B | independent acceptance tests | none | test writer | test_search.py | test_search.py | tests cover specified contract | pending | |
| C | integrated verification | A, B | chief | output report | results | actual CLI and test output | pending | |

Allowed status values: pending, running, review, passed, revise, blocked, skipped. A task becomes ready only after all dependencies pass. A skipped or blocked prerequisite prevents dependent execution unless the user explicitly changes the requirement; record why. Preserve task IDs through repair rounds. Record the command, exit result, and relevant artifact path, or why the check could not run. Do not paste secrets or unnecessary personal data. Re-read the plan after a resumed session before dispatching tasks again.

Default repair limit: two targeted rounds per failed task; stop if permission is needed, the plan is invalid, the user cancels, or the limit is exhausted. Deliver partial work with clear limitations instead of falsely claiming completion.
