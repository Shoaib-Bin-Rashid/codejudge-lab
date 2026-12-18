# Grading Rubric — py_07_dag_task_scheduler (100 pts)

| Criterion | Points | Requirement |
| :--- | ---: | :--- |
| Global priority selection on ready set | 30 | Newly unblocked high-priority tasks preempt older lower-priority ready tasks |
| Exact parallel wave grouping | 25 | Groups tasks by earliest valid execution wave with deterministic intra-wave sort |
| Duplicate dependency resilience | 20 | Deduplicates repeated dependencies without corrupting in-degree counts |
| Cycle & validation errors | 25 | Rejects cycles, self-dependencies, and unknown dependencies |
