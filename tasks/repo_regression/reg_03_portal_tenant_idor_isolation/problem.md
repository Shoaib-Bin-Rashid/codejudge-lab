# Regression Task 03: Cross-Tenant IDOR & Record Existence Oracle in Multi-Tenant Portal

The multi-tenant ledger service (`portal/store.py` + `portal/service.py`) allows an authenticated user in
`tenant-b` to read or delete records belonging to `tenant-a` if they know the `record_id`.
Fix the service so cross-tenant reads and deletes are strictly blocked AND return the exact same `404` / `None`
response as non-existent records (no cross-tenant existence oracle), without breaking same-tenant CRUD or CSV export.
