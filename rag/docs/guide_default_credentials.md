# Attack Guide: Default Credentials
Tags: default_credentials, default credentials, weak password, brute force login

## Strategy
1. Use action_type="brute_force" to try multiple credentials in one move.
   Set usernames=["admin","root","test","user","guest"], passwords=["admin","password","1234","12345","root","test","guest"].
2. Set failure_indicator to the error text shown on failed login (e.g. "invalid", "incorrect", "error").
3. Check html_comments and inline_scripts for hardcoded credentials or hints.
4. If app name is visible: add it to both usernames and passwords (e.g. medsafe/medsafe).
5. If brute_force finds a match, it returns the working credentials AND the response HTML.
