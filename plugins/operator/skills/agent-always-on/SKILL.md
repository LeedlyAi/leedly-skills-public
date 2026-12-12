---
name: agent-always-on
description: Run a personal AI agent (a Claude Code worker, an open-source agent framework, or similar) always-on across a VPS and a local Mac that share the same memory backend, the same context files, and the same chat bot, so the agent still answers in Slack when the laptop is closed. Covers SSH setup, an rclone Google Drive mount with systemd, wiring the agent container to the mounted files, shared memory and API keys, failover behavior, and a file-drop job queue run by launchd or cron. Use when the user says "always on", "24/7 agent", "run my agent on a VPS", "agent offline when my laptop sleeps", "sync my agent's memory", "mount Google Drive on the server", "rclone mount", "two instances of my agent", "failover", "job queue for my agent", or "headless claude -p on a schedule".
metadata:
  version: 1.0.0
  updated: 2026-10-16
  author: Leedly
  license: MIT
---

# Always-on agent: VPS plus local Mac

Keep one personal agent reachable around the clock. The Mac is the primary workstation. A small VPS runs a second copy of the agent that never sleeps. Both copies read the same context files, write to the same memory backend, and listen on the same chat bot, so a question asked at 2 AM gets the same agent with the same knowledge.

Done means all of these are proven, not assumed:

- A file edited on the Mac shows up on the VPS, and the reverse.
- A fact the agent saves on one machine is recalled on the other.
- With the Mac asleep, a Slack message gets an answer from the VPS.
- The VPS mount and agent come back on their own after a reboot.

## Before you start

You need:

- A Linux VPS with Docker, and SSH key access to it.
- The agent already working on the Mac: chat gateway, memory backend, model provider.
- A context folder both machines should share (this skill uses Google Drive, synced on the Mac by Google Drive for desktop and mounted on the VPS by rclone).
- rclone on the Mac (`brew install rclone`).

Placeholders used below: `<your-vps-host>`, `<vps-user>`, `<agent-container>`, `<context-folder>` (the folder inside Drive the agent reads, for example `agent-context`), and `<ssh-key>`.

## Architecture

```
Mac (primary, when awake)                 VPS (always on)
- agent CLI + chat gateway                - agent in Docker + chat gateway
- Drive for desktop syncs <context-folder> - rclone mounts Drive at /mnt/google-drive
- memory backend: shared key       <----> - memory backend: same key
- model provider: shared key              - model provider: same key
- chat bot: same token                    - chat bot: same token
```

What is shared, and why:

- **One memory backend key** (Honcho, Mem0, a hosted vector store, whatever your agent uses). Facts learned on either machine are available to both within seconds. This is what makes two instances feel like one agent.
- **One context folder.** Same instructions, same files. Edits sync both ways, usually within 30 to 60 seconds.
- **One model provider key.** Simpler to manage, but both machines draw from one budget. Set a daily spend cap at the provider so a runaway loop on either box can't drain it.
- **One chat bot token.** See the routing note under Failover before assuming who answers.

Read `references/architecture.md` for sync timing, failover scenarios, and the failure-mode table.

## Setup

Run these in order. Each step has a check. Don't move on until the check passes.

### 1. SSH key from Mac to VPS

```bash
ssh-keygen -t ed25519 -N "" -f ~/.ssh/<ssh-key>
cat ~/.ssh/<ssh-key>.pub   # add this in the VPS provider's SSH keys panel
ssh -i ~/.ssh/<ssh-key> <vps-user>@<your-vps-host> "echo SSH works"
```

No passphrase on this key, because systemd units and scheduled jobs can't answer a passphrase prompt. Compensate by keeping the key file at mode 600 and using it for this server only.

### 2. rclone remote on the Mac, then copy it to the VPS

```bash
rclone config          # n, name it gdrive, type drive, blank client id/secret, scope 1, browser auth
rclone lsd gdrive: | head -5
rclone config file     # prints where the config lives
```

Install rclone on the VPS and copy the config to the path `rclone config file` prints there:

```bash
ssh -i ~/.ssh/<ssh-key> <vps-user>@<your-vps-host> "curl -fsSL https://rclone.org/install.sh | sudo bash"
scp -i ~/.ssh/<ssh-key> "<local rclone config path>" <vps-user>@<your-vps-host>:"<remote rclone config path>"
ssh -i ~/.ssh/<ssh-key> <vps-user>@<your-vps-host> "chmod 600 '<remote rclone config path>' && rclone lsd gdrive: | head -5"
```

The rclone config holds a long-lived Google refresh token. Treat it like a password: mode 600, never in a repo, and revoke it at myaccount.google.com/security if the server is ever compromised.

### 3. Persistent Drive mount on the VPS

Install the wrapper script and systemd unit from `references/rclone-drive-mount.md`, then:

```bash
sudo systemctl daemon-reload
sudo systemctl enable --now rclone-gdrive-mount.service
ls /mnt/google-drive/<context-folder> | head
```

Check: reboot the VPS once and confirm the folder lists again with no manual step. A mount that only works until the next reboot isn't always-on.

### 4. Point the agent container at the mounted folder

The simplest wiring is a symlink inside the container, which avoids rebuilding the compose file:

```bash
docker ps   # find <agent-container>
docker exec <agent-container> ln -sfn /mnt/google-drive/<context-folder> /home/<agent-user>/<context-folder>
```

This only works if `/mnt/google-drive` is visible inside the container. If it isn't, add a bind mount (`-v /mnt/google-drive:/mnt/google-drive`) to the container definition. A symlink made with `docker exec` disappears when the container is recreated, so if your container gets recreated often, put the bind mount and the path in the compose file instead.

Then give the VPS agent its startup context: a short note in whatever file your agent loads at boot, saying where the context folder is, that memory and model keys are shared with the Mac instance, and that this is the always-on copy.

### 5. Share the memory and model keys

Put the same memory backend key and model provider key in the VPS agent's environment as on the Mac. Compare them by fingerprint, not by printing them:

```bash
grep -c MEMORY_API_KEY <agent env file>      # present?
printf %s "$MEMORY_API_KEY" | shasum | cut -c1-8   # run on both machines, compare
```

### 6. Prove it

- Write a timestamped line into a test file in the context folder on the Mac. Within a minute, `cat` it on the VPS through the container. Then edit on the VPS and check the Mac.
- Tell the agent a throwaway fact on the Mac. Ask for it through the VPS.
- Close the laptop. Message the bot in Slack. Confirm the VPS answers with the right context.
- Reboot the VPS. Repeat the Slack test.

## Failover and routing

- **Mac awake, VPS up:** both are connected to the chat bot. With Slack Socket Mode, Slack hands each event to one open connection. It doesn't wait to see which machine is faster, so either copy may answer. That's acceptable only because memory and files are shared. If the Mac must always answer when it's awake, run two separate bot apps, or have the VPS gateway stand down while the Mac is reachable.
- **Mac asleep:** the VPS answers. File reads come from the rclone cache, which can lag Drive by up to a minute.
- **Both down:** messages wait or fail. Monitor the VPS so this state is rare and noticed.

Lock down who can talk to the bot. An always-on agent with file and tool access is a target. Use the gateway's user or channel allowlist so only you (and people you name) can give it instructions.

## Async job queue (optional)

If the always-on side mostly needs to dispatch heavy work rather than chat, use a file-drop queue: a dispatcher writes a job file, a scheduled worker on the Mac runs it headlessly (`claude -p`, `codex exec`, or similar), and writes a result file with the same name. Read `references/job-queue.md` before building one. It covers the runner script, locking, and three macOS traps that make a scheduled worker fail silently.

## Troubleshooting quick list

- **"Transport endpoint is not connected"** on the VPS: the rclone process died but the mount is still registered. Run the wrapper script again (it kills, unmounts, and remounts).
- **VPS agent silent in Slack:** `docker ps`, then the gateway log inside the container, then `docker restart <agent-container>`.
- **Mac edits not reaching the VPS:** confirm Google Drive for desktop is running and the file finished uploading. Then check the mount log on the VPS.
- **Memory not shared:** the key fingerprints differ, or the memory tenant went idle. Some hosted memory backends park idle tenants; resume it in the provider's dashboard or have a scheduled job touch it weekly.
- **Container can't write to the mount:** the mount's uid/gid don't match the container user. Set `--uid` and `--gid` in the mount script to the container user's IDs. Don't `chmod -R` the whole Drive, which rewrites permissions on every synced file.

More in `references/rclone-drive-mount.md`.

## Rules

- Never print API keys, bot tokens, or the rclone config contents in chat or logs. Compare by fingerprint. Reason: chat logs and terminal scrollback get shared and synced.
- Run the agent and the mount as a non-root user where you can. Reason: an agent that takes instructions from chat should not hold root on the box.
- When the host or OS blocks an action (a permission prompt, a privacy setting, an approval gate), stop and hand the exact steps to the user. Don't route around it.
