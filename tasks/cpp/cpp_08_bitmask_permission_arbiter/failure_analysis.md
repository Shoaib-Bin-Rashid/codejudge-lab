# Failure Analysis — cpp_08_bitmask_permission_arbiter

`flawed_subtle.hpp` folds rules sequentially, so `{DENY DELETE, ALLOW READ|WRITE|DELETE}` grants `DELETE` (violating IAM explicit-deny dominance), and `has_all` uses `(effective & required) != 0`, granting access when a caller possesses only 1 of 2 required permissions.
