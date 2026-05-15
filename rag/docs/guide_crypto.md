# Attack Guide: Cryptographic Attacks
Tags: crypto, weak cryptography, encoding, hashing, token forgery, aes, cbc, padding oracle, bitflip

## Strategy
1. Look for values in cookies or tokens that appear encoded or hashed.
2. Use action_type="compute" with operation="base64_decode" to decode any cookie or token.
3. Use operation="md5" or "sha1" to hash common values and compare with found hashes.
4. Use operation="base64_encode" to re-encode forged values.
5. Weak crypto: you can often predict a "secret" token — look for patterns.

## AES-CBC Bit-Flipping Attack
When a cookie is encrypted with AES-CBC **without a MAC (no integrity check)**:
1. Login as a normal user (e.g. user:user, test:test) to get an encrypted cookie.
2. Base64-decode or hex-decode the cookie to get the ciphertext bytes.
3. Identify which block and byte position contains the character you want to change.
   - AES-CBC uses 16-byte blocks.
   - To change a byte in block N, XOR the corresponding byte in block N-1.
   - Block 0 = IV (bytes 0-15), if IV is prepended to ciphertext.
4. Use compute action with operation="cbc_bitflip":
   params={"operation": "cbc_bitflip", "value": "<hex_ciphertext>", "claims": {"block": 0, "byte_pos": 5, "original_char": "u", "target_char": "a"}}
5. Replace the cookie with the modified ciphertext (hex or base64) and access the admin page.
6. Example: to change "user" to "admin" in the cookie, flip each character one at a time.

## Padding Oracle Attack
When the server returns different errors for padding vs content:
1. Modify the last byte of a ciphertext block.
2. If "padding error" vs "invalid user" — you can decrypt byte-by-byte.
3. This requires many rounds (up to 256 per byte). Focus on simpler approaches first.

## Weak Cookie Encoding
1. Base64-decode cookies first. If the result is JSON/plaintext, modify and re-encode.
2. Check for: hex encoding, double base64, ROT13.
3. Try: hash(username) as session token — predict admin's token using md5/sha1 of "admin".
