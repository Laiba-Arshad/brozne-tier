# Digital FTE - Personal AI Agent

## Overview
This is a Minimum Viable Deliverable (MVD) for an autonomous agent that manages personal/business affairs using a local-first, agent-driven, human-in-the-loop approach.

## Setup & Running
1.  **Prerequisites:** Python 3.x, `gemini-cli`, `watchdog` library.
2.  **Start the Agent:**
    Run the provided PowerShell script:
    ```powershell
    .\start_agent.ps1
    ```
    Alternatively, run the components manually:
    ```bash
    python filesystem_watcher.py &
    python orchestrator.py &
    ```

## Functionality
- **Inbox Processing:** Drop files into the `/Inbox` folder. The agent will move them to `/Needs_Action`.
- **Automatic Handling:** The agent periodically scans `/Needs_Action` and processes files based on `Company_Handbook.md`.
- **Human-in-the-Loop:** Sensitive actions (like payments) will generate an approval request in `/Pending_Approval`. Move these to `/Approved` to proceed (future implementation) or review manually.
- **Dashboard:** Check `Dashboard.md` for real-time status and activity logs.

## Directory Structure
- `/Inbox`: Drop files here.
- `/Needs_Action`: Pending tasks.
- `/Done`: Completed tasks.
- `/Pending_Approval`: Sensitive tasks waiting for confirmation.
# brozne-tier
