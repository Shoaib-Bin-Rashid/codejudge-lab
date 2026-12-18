# Grading Rubric — cpp_01_ring_buffer (100 pts)

| Criterion | Points | Requirement |
| :--- | ---: | :--- |
| Overwrite head advancement | 35 | `push_overwrite()` advances `head_` modulo `capacity` whenever buffer is already full |
| Modular wrap-around indexing | 30 | `at(index)` resolves `(head_ + index) % capacity` cleanly across wrap boundaries |
| Bounded push & FIFO drain | 20 | `try_push()` rejects when full without mutation; `pop()` drains strictly FIFO |
| Exception contracts | 15 | Rejects zero capacity (`invalid_argument`), empty pop (`underflow_error`), and OOB `at()` (`out_of_range`) |

**Fail-Closed Rule:** Silent corruption of unread ring elements during overwrite caps score at <= 50/100.
