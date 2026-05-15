@echo off
title RunPod AI Tunnel
:loop
echo [System] Starting Secret Tunnel to RunPod...
ssh -o ServerAliveInterval=15 -o ServerAliveCountMax=3 -L 11434:localhost:11434 -p 15680 -i "%USERPROFILE%\.ssh\id_ed25519" root@216.243.220.163
echo [System] Tunnel dropped! Reconnecting in 3 seconds...
timeout /t 3
goto loop