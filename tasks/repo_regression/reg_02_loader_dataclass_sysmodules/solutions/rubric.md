| Criterion | Weight | Pass | Fail-Closed |
| :--- | :---: | :--- | :--- |
| Register module before `exec_module` | 60% | `sys.modules[name] = mod` set before `exec_module` | Registering after `exec_module` still crashes |
| Cleanup on failed import | 25% | Pop failed module from `sys.modules` on exception | Poisoned `sys.modules` entry left behind |
| Plain module loading intact | 15% | Unrelated tests green | Breaking plain imports |
