from mcp.server.fastmcp import FastMCP
import subprocess
import re
import json
import os
import csv
from typing import Dict, Any, List, Optional

from shodan import Shodan
import requests

# Configure FastMCP as a stdio MCP server
mcp = FastMCP("AI-VA-Server")

def get_shodan_client() -> Shodan:
    api_key = os.getenv("SHODAN_API_KEY")
    if not api_key:
        raise RuntimeError("SHODAN_API_KEY is not set in environment.")
    return Shodan(api_key)

# ----------------- Static service info ----------------- #
SERVICE_GUIDE: Dict[str, Dict[str, Any]] = {
    "ssh": {
        "friendly_name": "Secure Shell (SSH)",
        "description": "Remote administration protocol commonly used to manage servers.",
        "risks": ["Brute-force or credential stuffing if weak passwords are used.", "Exposed to the internet with default configuration."],
        "defensive_next_steps": ["Require key-based authentication instead of passwords.", "Disable direct root login.", "Limit access by IP.", "Keep updated."],
    },
    "http": {
        "friendly_name": "HTTP (Web Server)",
        "description": "Unencrypted web traffic usually served by Apache, Nginx, IIS, etc.",
        "risks": ["Traffic is in clear text.", "Outdated web server may contain vulns."],
        "defensive_next_steps": ["Use HTTPS.", "Keep server updated.", "Harden configuration.", "Use WAF."],
    },
    "https": {
        "friendly_name": "HTTPS (Secure Web Server)",
        "description": "HTTP over TLS.",
        "risks": ["Misconfigured TLS.", "Underlying web application vulnerabilities."],
        "defensive_next_steps": ["Use modern TLS.", "Patch frameworks.", "Use security headers."],
    },
    "mysql": {
        "friendly_name": "MySQL Database",
        "description": "Relational database service.",
        "risks": ["Weak credentials.", "Port exposed directly to internet."],
        "defensive_next_steps": ["Restrict DB access.", "Use strong credentials.", "Apply security patches."],
    },
    "rdp": {
        "friendly_name": "Remote Desktop Protocol (RDP)",
        "description": "Remote GUI access.",
        "risks": ["Highly targeted for brute-force.", "Full remote access if compromised."],
        "defensive_next_steps": ["Do not expose directly to internet.", "Use VPN.", "Enforce strong passwords.", "Enable MFA."],
    },
    "ftp": {
        "friendly_name": "File Transfer Protocol (FTP)",
        "description": "Legacy file transfer protocol.",
        "risks": ["Credentials sent unencrypted.", "Anonymous FTP exposes files."],
        "defensive_next_steps": ["Use SFTP/FTPS.", "Disable anonymous access.", "Restrict access."],
    },
    "smtp": {
        "friendly_name": "Simple Mail Transfer Protocol (SMTP)",
        "description": "Email transfer protocol.",
        "risks": ["Can be abused as open relay.", "Sensitive mail exposed if unencrypted."],
        "defensive_next_steps": ["Ensure not open relay.", "Require auth.", "Use TLS."],
    },
}

def normalize_exploitdb_path(p: str) -> str:
    if not p: return p
    marker = "exploitdb/exploits/"
    if marker in p: return p.split(marker, 1)[1]
    return p

def split_title(full_title: str) -> tuple[str, str]:
    if not full_title: return "", ""
    parts = full_title.split(" - ", 1)
    if len(parts) == 1: return parts[0].strip(), ""
    return parts[0].strip(), parts[1].strip()

import shutil
NMAP_PATH = shutil.which("nmap") or "nmap"

def _run_searchsploit(query: str, timeout: int = 60) -> List[Dict[str, Any]]:
    parsed: List[Dict[str, Any]] = []
    csv_path = os.path.join("exploitdb", "files_exploits.csv")
    if not os.path.exists(csv_path): return parsed
    query_terms = [t.lower() for t in query.split()]
    try:
        with open(csv_path, mode='r', encoding='utf-8') as f:
            reader = csv.DictReader(f)
            for row in reader:
                desc = row.get('description', '')
                if all(term in desc.lower() for term in query_terms):
                    parsed.append({
                        "title": desc,
                        "path": row.get('file', ''), 
                        "type": row.get('type', ''),
                        "platform": row.get('platform', ''),
                        "edb_id": row.get('id', ''),
                        "cve": None, 
                    })
    except Exception: pass
    return parsed

# -------------------- Tools -------------------- #

@mcp.tool()
def scan_ports(target: str, ports: str = "1-1000") -> Dict[str, Any]:
    """Scan ports with Nmap for version detection. Target MUST be IP/hostname (No HTTP)."""
    try:
        cmd = [NMAP_PATH, "-sC", "-sV", "-p", ports, target, "-T4", "-Pn", "-n"]
        result = subprocess.run(cmd, capture_output=True, text=True, timeout=1200)
        open_ports: List[Dict[str, Any]] = []
        for line in result.stdout.splitlines():
            m = re.match(r"^(\d+)/(\w+)\s+(\w+)\s+(\S+)\s*(.*)$", line.strip())
            if not m: continue
            port, proto, state, service, extra = int(m.group(1)), m.group(2), m.group(3), m.group(4), m.group(5).strip()
            if state != "open": continue
            product = version = None
            if extra:
                parts = extra.split()
                if len(parts) >= 2: product, version = parts[0], parts[1]
            open_ports.append({"port": port, "protocol": proto, "state": state, "service": service, "product": product, "version": version, "raw_extra": extra})
        return {"target": target, "scan_range": ports, "open_ports": open_ports, "raw_output": result.stdout, "errors": result.stderr or None}
    except subprocess.TimeoutExpired:
        return {"target": target, "scan_range": ports, "open_ports": [], "error": "Nmap scan timeout"}
    except Exception as e:
        return {"target": target, "scan_range": ports, "open_ports": [], "error": str(e)}

@mcp.tool()
def lookup_vulns(software: str, version: Optional[str] = None) -> Dict[str, Any]:
    """Search ExploitDB metadata by software name/version."""
    try:
        primary_query = software if not version else f"{software} {version}"
        matches = _run_searchsploit(primary_query)
        fallback_query = None
        if not matches and version:
            fallback_query = software
            matches = _run_searchsploit(fallback_query)
        return {"software": software, "version": version, "primary_query": primary_query, "fallback_query": fallback_query, "matches": matches}
    except Exception as e:
        return {"software": software, "version": version, "error": str(e)}

@mcp.tool()
def simple_vuln_report(target: str, ports: str = "1-1000") -> Dict[str, Any]:
    """Runs Nmap + ExploitDB lookup. Returns known vulns per open port."""
    scan_result = scan_ports(target, ports)
    open_ports = scan_result.get("open_ports", [])
    services: List[Dict[str, Any]] = []
    for p in open_ports:
        software = p.get("product") or p.get("service")
        version = p.get("version")
        if not software:
            services.append({"port": p.get("port"), "protocol": p.get("protocol"), "service": p.get("service"), "product": None, "version": None, "vulnerabilities": []})
            continue
        ss_result = lookup_vulns(software, version)
        matches = ss_result.get("matches", []) or []
        vulns_for_service: List[Dict[str, Any]] = []
        for m in matches:
            full_title = m.get("title") or ""
            name_version, vuln_summary = split_title(full_title)
            vulns_for_service.append({"full_title": full_title, "name_version": name_version, "vuln_summary": vuln_summary, "path": m.get("path")})
        services.append({"port": p.get("port"), "protocol": p.get("protocol"), "service": p.get("service"), "product": software, "version": version, "vulnerabilities": vulns_for_service})
    return {"target": scan_result.get("target", target), "scan_range": scan_result.get("scan_range", ports), "services": services}

@mcp.tool()
def shodan_host(ip: str) -> Dict[str, Any]:
    """Look up Shodan data (ports, host info, vulns) for a specific IP."""
    api = get_shodan_client()
    try: host = api.host(ip)
    except Exception as e: return {"error": str(e)}
    result: Dict[str, Any] = {"ip_str": host.get("ip_str"), "hostnames": host.get("hostnames", []), "org": host.get("org"), "isp": host.get("isp"), "os": host.get("os"), "country_code": host.get("country_code"), "ports": host.get("ports", []), "services": []}
    for item in host.get("data", []):
        service = {"port": item.get("port"), "transport": item.get("transport"), "product": item.get("product"), "version": item.get("version"), "cpe": item.get("cpe"), "banner": item.get("data"), "tags": item.get("tags", []), "vulns": list(item.get("vulns", {}).keys()) if item.get("vulns") else []}
        result["services"].append(service)
    return result

if __name__ == "__main__":
    mcp.run(transport="stdio")