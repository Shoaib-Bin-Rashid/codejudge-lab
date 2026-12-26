# Task py_07: Deterministic Priority DAG Task Scheduler

## Problem Statement
Implement `schedule_tasks(tasks: dict[str, list[str]], priorities: dict[str, int] | None = None) -> dict`
where `tasks` maps `task_id -> list_of_dependency_task_ids` (every dependency must finish before `task_id`).
Higher integer priority runs earlier (default priority `0`). Ties in priority break by lexicographically smaller `task_id`.
`priorities` may be omitted or may list only some tasks; unlisted tasks have priority `0`.

Return `{"order": list[str], "waves": list[list[str]]}`.

## Requirements & Edge Cases
1. **Missing Dependency Validation:** If a task lists a dependency not present in `tasks`, raise `ValueError`.
2. **Self-Dependency & Cycle Detection:** If the graph contains any cycle (including `A -> A`), raise `ValueError`.
3. **Deterministic Serial Order (`order`):** At each step, among all currently ready tasks (in-degree 0), pick highest priority, breaking ties by smallest `task_id`. A task that becomes ready when its last dependency runs competes immediately with the tasks that were already ready.
4. **Parallel Execution Waves (`waves`):** List of waves where wave `i` contains all tasks whose dependencies all finished in waves `< i`, each wave sorted by `(-priority, task_id)`. Every task appears in exactly one wave, the earliest possible: wave `0` holds the tasks with no dependencies, and any other task is in wave `1 + max(wave of its dependencies)`. Priority never moves a task to a different wave.
5. **Duplicate Dependency Entries:** Duplicate entries in a task's dependency list (e.g. `{"B": ["A", "A"]}`) MUST be deduplicated cleanly without corrupting in-degree counts.

## Example
```python
schedule_tasks({"a": [], "low": [], "urgent": ["a"]}, {"a": 10, "low": 1, "urgent": 100})
# {"order": ["a", "urgent", "low"], "waves": [["a", "low"], ["urgent"]]}

schedule_tasks({"init": [], "lint": ["init"], "test": ["init"], "deploy": ["lint", "test"]}, {"test": 5, "lint": 1})
# {"order": ["init", "test", "lint", "deploy"], "waves": [["init"], ["test", "lint"], ["deploy"]]}
```
