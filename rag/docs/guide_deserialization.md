# Attack Guide: Insecure Deserialization
Tags: insecure_deserialization, deserialization, php serialize, pickle, yaml

## Strategy
1. Look for base64-encoded blobs in cookies, hidden fields, or request params.
2. Use action_type="compute" with operation="base64_decode" to decode and inspect.
3. PHP serialized looks like O:4:"User":... — use operation="php_serialize_forge" with claims={"role":"admin"} to forge.
4. For Python pickle: craft a payload that calls os.system to read the flag on unserialize.
5. For YAML: craft a YAML document using Python-specific object tags to execute OS commands.
