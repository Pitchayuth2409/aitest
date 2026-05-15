import subprocess

def search_exploitdb(query: str) -> str:
    """
    Searches the local Exploit Database for vulnerabilities.
    
    Args:
        query: The target software or CVE to search for (e.g., 'apache struts', 'CVE-2021-44228').
    """
    script_path = "./exploitdb/searchsploit"
    try:
        # Run the bash script via Git Bash on Windows
        result = subprocess.run(
            ["bash", script_path, query], 
            capture_output=True, 
            text=True,
            check=True
        )
        
        # If the search returns nothing, tell the LLM explicitly
        if not result.stdout.strip():
            return "No exploits found for this query."
            
        return result.stdout
    except Exception as e:
        return f"Error running SearchSploit: {str(e)}"