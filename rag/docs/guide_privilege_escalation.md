# Attack Guide: Privilege Escalation
Tags: privilege_escalation, privilege escalation, admin bypass, role manipulation

## Strategy
1. Read forms carefully — look for hidden fields: isAdmin, admin, role, user_type, privilege, is_staff, level, access.
2. If any hidden field has value "false", "0", "user" — change to "true", "1", "admin" in POST params.
3. After login as regular user, try: /admin, /dashboard, /api/admin, /users, /panel, /manage.
4. Add extra params to POST: role=admin, isAdmin=true, admin=1.
5. REST APIs: if GET /api/user/2 works, try PUT /api/user/2 with role=admin body.
6. Try HTTP method tampering if path returns 403.
7. Business logic: try steps out of order, skip steps, or repeat them.
8. If app shows price/quantity/balance — try negative values.
