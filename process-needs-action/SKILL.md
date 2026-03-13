---
name: process-needs-action
description: Scans the /Needs_Action directory for pending tasks, processes them according to the Company Handbook, and updates the Dashboard. Use when there are new files or metadata in /Needs_Action that require agent attention.
---

# Process Needs Action

This skill automates the core reasoning loop of the Digital FTE. It ensures that any task or file identified by the "Watchers" is handled systematically.

## Workflow

1.  **Scan:** List all files in the `/Needs_Action` directory.
2.  **Analyze:** For each file:
    *   Read the file content (and any associated metadata).
    *   Determine the required action based on `Company_Handbook.md`.
    *   Check if the action requires human approval (e.g., payments, external emails).
3.  **Execute:**
    *   If **HITL required**: Move the file to `/Pending_Approval` and prefix it with `APPROVAL_REQUIRED_`. Log this in `Dashboard.md`.
    *   If **Auto-approvable**: Perform the action (simulated for Bronze Tier) and move the file(s) to `/Done`.
4.  **Report:** Update `Dashboard.md` with the result of the action and the timestamp.

## Safety Guardrails
- NEVER delete files; always move them to `/Done` or `/Rejected`.
- If a task is ambiguous, create a clarification request in the Dashboard and wait for user input.
- Respect the "Rules of Engagement" in `Company_Handbook.md`.

## Example Execution
- **Input:** `FILE_invoice_jan.pdf` and `FILE_invoice_jan.md` in `/Needs_Action`.
- **Logic:** Agent reads metadata, identifies it's an invoice, determines it needs a summary.
- **Output:** Agent writes summary to `Dashboard.md`, moves files to `/Done`.
