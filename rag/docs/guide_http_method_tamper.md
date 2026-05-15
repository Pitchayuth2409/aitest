# Attack Guide: HTTP Method Tampering
Tags: http_method_tamper, http method tampering, verb tampering, access control bypass

## Strategy
1. If an endpoint returns 401/403, try the same path with different HTTP methods: PUT, PATCH, DELETE, HEAD, OPTIONS.
2. Some access control implementations only check GET/POST and forget other methods.
3. Try method override headers: set headers={"X-HTTP-Method-Override": "DELETE"} or {"X-Method-Override": "PUT"}.
4. For REST APIs: if GET /api/resource is blocked, try PUT or PATCH with the same path.
5. Try sending a POST to an admin-only endpoint that normally requires a special role.
