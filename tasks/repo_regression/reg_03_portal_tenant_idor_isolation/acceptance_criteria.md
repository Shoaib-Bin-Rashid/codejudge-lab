1. `get_record(session, record_id)` for another tenant's record MUST return `(404, {'error': 'not_found'})`.
2. `delete_record(session, record_id)` for another tenant's record MUST return `(404, {'error': 'not_found'})` and NOT mutate storage.
3. Status code and error body for a foreign tenant's existing record MUST match a non-existent record identically (no existence oracle).
4. Same-tenant reads, deletes, and OWASP CSV neutralization MUST remain green.
