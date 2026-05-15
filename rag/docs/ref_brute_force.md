# Brute Force Reference

## Default Credential Database

### Web Applications
| Application | Username | Password |
|---|---|---|
| Generic | admin | admin |
| Generic | admin | password |
| Generic | admin | 1234 |
| Generic | admin | 12345 |
| Generic | admin | admin123 |
| Generic | root | root |
| Generic | root | toor |
| Generic | test | test |
| Generic | user | user |
| Generic | guest | guest |
| WordPress | admin | admin |
| Tomcat | tomcat | tomcat |
| Tomcat | admin | s3cret |
| Tomcat | manager | manager |
| Jenkins | admin | admin |
| Joomla | admin | admin |
| phpMyAdmin | root | (empty) |
| phpMyAdmin | root | root |
| Grafana | admin | admin |
| Kibana | elastic | changeme |
| MongoDB | admin | admin |
| PostgreSQL | postgres | postgres |
| MySQL | root | (empty) |
| MySQL | root | root |
| Redis | (none) | (none) |
| SSH | root | root |
| SSH | root | toor |
| SSH | admin | admin |

### HTTP Authentication Headers
```
# Basic Auth
Authorization: Basic YWRtaW46YWRtaW4=          (admin:admin)
Authorization: Basic YWRtaW46cGFzc3dvcmQ=      (admin:password)
Authorization: Basic cm9vdDpyb290              (root:root)
Authorization: Basic dGVzdDp0ZXN0              (test:test)

# Bearer Token
Authorization: Bearer <jwt_token>
```

### Rate Limit Bypass Headers
```
X-Forwarded-For: 127.0.0.1
X-Real-IP: 10.0.0.1
X-Originating-IP: 192.168.1.1
X-Remote-IP: 172.16.0.1
X-Client-IP: 127.0.0.1
X-Forwarded-Host: 127.0.0.1
True-Client-IP: 127.0.0.1
```

### Response Analysis
- **Success**: HTTP 302, Set-Cookie with session token, "welcome", "dashboard", "logged in"
- **Failure**: HTTP 401, "invalid", "incorrect", "wrong password", "authentication failed"
- **Lockout**: HTTP 429, "too many attempts", "locked", "rate limit"
- **User exists**: Different error for "wrong password" vs "user not found"
