
# 🏛️ MAXIMUS IMPERIAL SYSTEMS: JOINT LAUNCHER
Write-Host "--- 🏛️ Launching Maximus Imperial Conglomerate ---" -ForegroundColor Gold

# Kill existing processes
Write-Host "Cleaning existing processes..." -ForegroundColor Gray
pkill -f bot.py
pkill -f onboarding_server.py

# Launch the Onboarding Server (Flask) in a new background job
Write-Host "Launching Imperial Onboarding Portal (Port 5000)..." -ForegroundColor Cyan
Start-Process python -ArgumentList "onboarding_server.py" -NoNewWindow

# Launch the Telegram Bot
Write-Host "Launching Maximus Sovereign Bot..." -ForegroundColor Green
python bot.py
