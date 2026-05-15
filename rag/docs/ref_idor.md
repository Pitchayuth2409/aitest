# IDOR - Insecure Direct Object Reference
Tags: IDOR, insecure direct object reference, access control, user ID, parameter tampering

## Techniques
- Increment/change ID in URL: `/api/users/2` → `/api/users/1`
- Change user parameter in POST body: `{"user_id": 2}` → `{"user_id": 1}`
- Horizontal to vertical: access another user's data, then try admin/staff accounts
