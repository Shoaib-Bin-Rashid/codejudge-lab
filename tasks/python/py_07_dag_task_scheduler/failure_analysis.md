# Failure Analysis — py_07_dag_task_scheduler

## Flawed Candidate Defect (`candidates/flawed_subtle.py`)
1. Uses a FIFO queue instead of a priority heap, so once `low` is enqueued at t=0, a newly unblocked `urgent` task (priority 100) gets stuck behind `low`.
2. Fails to deduplicate `deps` per task (`["a", "a"]`), inflating `indeg` and causing false cycle errors on valid graphs.
3. Emits a single flat wave instead of true dependency-depth parallel waves.

## Failing Benchmark Tests
- `test_simple_chain_and_waves`
- `test_duplicate_dependencies_handled_cleanly`
- `test_newly_unblocked_high_priority_preempts_queued_low_priority`
- `test_diamond_graph_waves`
