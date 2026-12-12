# Architecture, sync timing, and failure modes

Read this when deciding whether this setup fits, or when diagnosing which half of the system broke.

## Sync paths

| Change made on | Path | Typical delay until the other side sees it |
|---|---|---|
| Mac | Drive for desktop uploads, then the VPS rclone cache refreshes | 30 to 60 seconds |
| VPS | rclone uploads, then Drive for desktop downloads | 20 to 40 seconds |
| Drive web UI | both sides pull | about 30 seconds |
| Memory (either side) | shared backend | seconds |

Two machines editing the same file inside that window can produce a Drive conflict copy. Keep files the agent writes often (logs, scratch notes) per machine, and keep shared files mostly read-only from the VPS side.

## Scenarios

- **Mac awake, VPS up.** Both hold a connection to the chat bot. Slack Socket Mode delivers each event to one connection, so either may answer. Shared memory and files make the answers consistent.
- **Mac asleep, VPS up.** The VPS answers, with context from the rclone cache and memory from the shared backend.
- **Both down.** Nothing answers. Monitor the VPS (an uptime check on the gateway, or a scheduled ping that alerts you on failure).

## Failure modes

| Failure | Mac agent | VPS agent | What you see | Recovery |
|---|---|---|---|---|
| Mac crashes or sleeps | down | up | VPS answers | none needed |
| VPS rclone mount dies | up | file reads fail | wrong or missing context from VPS | wrapper script, systemd restart |
| Memory backend down | no memory | no memory | both answer, nothing recalled | wait, or check provider status |
| Drive sync stalls | fresh local files | stale cache | VPS answers from old files | restart Drive for desktop, remount |
| Model provider down | stuck | stuck | both fail | a fallback model at a second provider |

## Costs

Both machines spend from the same model provider key. A loop or a chatty job on one box burns the shared budget. Set a hard daily cap at the provider and check usage daily for the first week.

## When this fits

Good fit:

- You want the agent answering in chat when you're away from the laptop.
- You run scheduled or overnight work that shouldn't depend on the laptop being awake.
- You want redundancy: the Mac stays primary, the VPS covers gaps.

Poor fit:

- You only use the agent in a terminal while you're at the keyboard. Local-only is simpler.
- You need file changes visible on both sides within a few seconds. The Drive round trip is too slow; use a git repo with push/pull hooks or a shared database instead.
- You need separate budgets per machine. Use separate provider keys.
