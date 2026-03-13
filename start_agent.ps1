# Startup script for the Digital FTE Agent

Write-Host "Starting Digital FTE Agent..."

# Ensure the required directories exist
if (!(Test-Path -Path "Inbox")) { New-Item -ItemType Directory -Path "Inbox" }
if (!(Test-Path -Path "Needs_Action")) { New-Item -ItemType Directory -Path "Needs_Action" }
if (!(Test-Path -Path "Done")) { New-Item -ItemType Directory -Path "Done" }
if (!(Test-Path -Path "Pending_Approval")) { New-Item -ItemType Directory -Path "Pending_Approval" }

# Start the filesystem watcher
Write-Host "Starting Filesystem Watcher..."
Start-Process python -ArgumentList "filesystem_watcher.py" -WindowStyle Hidden

# Start the orchestrator
Write-Host "Starting Orchestrator Loop..."
Start-Process python -ArgumentList "orchestrator.py" -WindowStyle Hidden

Write-Host "Agent is running in the background."
Write-Host "Monitor activity in Dashboard.md."
