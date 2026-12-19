# Regression Task 02: Dynamic Module Loader Crashes on Postponed-Annotation `@dataclass`

`loader/dynamic.py` loads Python modules from arbitrary file paths using `importlib.util.spec_from_file_location`.
Plain function modules load cleanly, but any target module combining `from __future__ import annotations`
with `@dataclass` crashes inside `exec_module` with `AttributeError: 'NoneType' object has no attribute '__dict__'`.
Fix `load_module_from_path()` so dataclass modules load cleanly without leaking partially initialized entries
on import error.
