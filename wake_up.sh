#!/bin/bash

echo "🚀 Initiating AI-Pentest Assistant Boot Sequence..."

# 1. Cure Cloud Amnesia (Install system tools)
echo "📦 Checking and installing system dependencies (nmap, unzip, zstd)..."
apt-get update -y
apt-get install nmap unzip zstd -y

# 2. Wake Up the Brain (Ollama)
echo "🧠 Checking AI Engine..."
if ! command -v ollama &> /dev/null; then
    echo "⚙️ Ollama missing. Installing now..."
    curl -fsSL https://ollama.com/install.sh | sh
fi

echo "🔗 Linking to permanent 45GB brain storage..."
pkill ollama
rm -rf ~/.ollama
ln -s /workspace/ollama_brain ~/.ollama

echo "⚡ Starting Ollama server in the background..."
ollama serve &

# Give the engine 3 seconds to fully wake up
sleep 3

# 3. Launch the App
echo "💻 Activating Python environment and launching Streamlit..."
source /workspace/venv/bin/activate
cd /workspace/ai-va-mcp
streamlit run app.py