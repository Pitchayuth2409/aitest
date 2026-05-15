# Deserialization Attacks Reference
Tags: deserialization, PHP serialize, Java, ysoserial, Python pickle, insecure deserialization

## PHP
- Identify `O:` pattern in cookie; modify object properties in base64-decoded blob, re-encode

## Java
- ysoserial: `java -jar ysoserial.jar CommonsCollections6 'id' | base64 > payload`

## Python Pickle
- Crafted pickle that calls `os.system`
