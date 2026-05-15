# Attack Guide: GraphQL
Tags: graphql, graphql injection, introspection

## Strategy
1. Check /graphql first, then /graphiql, /api/graphql, /v1/graphql, /query.
2. Send a GET request first — if GraphiQL UI loads, read the schema from the sidebar.
3. Introspection: POST with json_body:true, use a query param with the __schema introspection query to get all type names and fields.
4. Once schema is known: query for any field named flag, secret, token, prescription, admin.
5. IDOR: if query takes user_id argument, try user_id values 1, 2, 3 to access other users.
6. NoSQL + GraphQL: try MongoDB operator injection inside GraphQL argument values.

## Introspection Query
{"query": "{__schema{types{name,fields{name,type{name}}}}}"}
