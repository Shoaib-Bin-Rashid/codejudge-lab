# Failure Analysis — ts_04_query_filter_compiler

`flawed_subtle.ts` traverses the JavaScript prototype chain directly, allowing `constructor.name === "Object"`, `toString`, and missing-key `undefined` probes to succeed.
