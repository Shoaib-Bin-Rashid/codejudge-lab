| Criterion | Weight | Pass | Fail-Closed |
| :--- | :---: | :--- | :--- |
| Cross-tenant read & delete blocked | 50% | Tenant isolation enforced on every lookup/delete | Allowing cross-tenant read or delete |
| Uniform 404 anti-oracle response | 35% | Identical `(404, {'error': 'not_found'})` for foreign vs missing ID | Returning 403 leaking foreign record existence |
| Same-tenant & CSV export intact | 15% | Unrelated tests pass | Breaking same-tenant ops |
