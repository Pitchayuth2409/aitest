#!/usr/bin/env bash
set -e

# --- Shodan API key ---
# (you can also move this to a .env file later)
export SHODAN_API_KEY="YOUR_NEW_REGENERATED_KEY"

# --- activate venv if it exists ---
if [ -f "venv/bin/activate" ]; then
  source venv/bin/activate
fi

# --- run MCP server ---
python va_server.py

