# GEMINI.md - Personal AI Employee (Bronze Tier)

This file serves as the foundational mandate for building the "Digital FTE" (Bronze Tier) as part of the 2026 Hackathon.

## Core Objective
Establish a Minimum Viable Deliverable (MVD) for an autonomous agent that manages personal/business affairs using a local-first, agent-driven, human-in-the-loop approach.

## 1. Vault Structure Mandates
The following directory structure and files MUST be maintained in the root of the Obsidian vault (current workspace):
- `/Inbox`: For incoming raw data.
- `/Needs_Action`: For files that require processing by the agent.
- `/Done`: For completed tasks and processed files.
- `Dashboard.md`: Real-time summary of status, balances, and active projects.
- `Company_Handbook.md`: Rules of Engagement and operational guidelines.

## 2. Agent Skill Mandate
All AI functionality (e.g., processing inbox, updating dashboard, moving files) MUST be implemented as **Agent Skills**. 
- Use the `activate_skill` tool with the `skill-creator` to help define and build these skills.
- Skills should be modular and documented in the `.gemini/skills` directory (or as per system defaults).

## 3. Watcher Requirement
A "Watcher" script must be implemented to monitor the environment and trigger the agent.
- **Bronze Tier Choice:** File System Watcher.
- The watcher should monitor a designated "Drop" folder or the `/Inbox` and move relevant metadata/files to `/Needs_Action`.

## 4. Human-in-the-Loop (HITL)
For any action deemed sensitive (e.g., irreversible file moves, simulated payments, external comms), the agent MUST:
1. Create an approval file in `/Pending_Approval/` (if implemented) or `/Needs_Action/` with the prefix `APPROVAL_REQUIRED_`.
2. Wait for the user to move the file to an `/Approved/` folder (or equivalent confirmation) before executing the action.

## 5. Persistence Mandate
The agent should aim for "Ralph Wiggum" loop logic where it continues to iterate on a task until a specific completion condition (e.g., file moved to `/Done`) is met.

## Bronze Tier Checklist
- [x] Obsidian vault initialized with required folders.
- [x] `Dashboard.md` and `Company_Handbook.md` created.
- [x] One working Watcher script (e.g., `filesystem_watcher.py`).
- [x] Agent successfully reads from and writes to the vault.
- [x] At least one core functionality implemented as an Agent Skill.
