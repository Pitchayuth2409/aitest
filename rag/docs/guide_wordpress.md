# Attack Guide: WordPress
Tags: wordpress, wp-login, wp-admin, cms exploit

## Strategy
1. Try /wp-login.php with admin/admin, admin/password.
2. Check /wp-json/wp/v2/users for username enumeration.
3. If logged in: access /wp-admin/theme-editor.php to inject PHP into a theme file.
4. Try /wp-content/uploads/ for direct file access.
