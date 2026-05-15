# Brute Force Attack Guide

## Overview
Brute force attacks systematically try credential combinations to gain unauthorized access. In CTF contexts, targets often have weak or default credentials.

## Attack Strategy

### Step 1: Identify Login Endpoint
- GET / to find the login form
- Check form action URL and field names (username, password, email, user, pass)
- Check for hidden fields (csrf_token, _token) that must be included

### Step 2: Common Credential Pairs
Try these in order:
- admin:admin
- admin:password
- admin:1234
- admin:12345
- admin:admin123
- root:root
- root:toor
- test:test
- user:user
- guest:guest
- administrator:administrator

### Step 3: Username Enumeration
- Try registering a known username — error may reveal if it exists
- Check /api/users, /wp-json/wp/v2/users for user lists
- Timing attacks: valid usernames may take longer to respond

### Step 4: Rate Limiting Bypass
- Add X-Forwarded-For header with different IPs
- Add X-Real-IP header
- Use different User-Agent strings
- Try case variations: Admin, ADMIN, aDmIn

### Step 5: Response Analysis
- Success indicators: redirect to /dashboard, "welcome", "logged in", Set-Cookie with session
- Failure indicators: "invalid", "incorrect", "wrong", "failed", HTTP 401

## Key Payloads
```
# Form-based login
POST /login
Content-Type: application/x-www-form-urlencoded
username=admin&password=admin

# JSON-based login
POST /api/login
Content-Type: application/json
{"username":"admin","password":"admin"}

# Basic auth
Authorization: Basic YWRtaW46YWRtaW4=
```

## Common Mistakes
- Forgetting to include CSRF tokens
- Not checking if API expects JSON vs form data
- Not reading response body for clues about valid usernames
- Ignoring Set-Cookie headers that indicate successful auth
