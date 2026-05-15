# JWT Attacks Reference
Tags: JWT, JSON web token, alg none, weak secret, RS256, HS256, token forging

## Decode
- jwt.io or: `echo "<payload>" | base64 -d`

## Alg=none Attack
- Set `"alg":"none"` in header, strip signature, keep trailing dot

## Weak Secret Brute Force
- `hashcat -a 0 -m 16500 <token> /usr/share/wordlists/rockyou.txt`

## RS256 to HS256
- Sign with server's public key as HMAC secret
