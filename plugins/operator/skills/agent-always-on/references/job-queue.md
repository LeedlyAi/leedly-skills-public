# File-drop job queue with a scheduled headless worker

Read this before building a queue where an agent (or you) drops a job file and a scheduled worker on the Mac runs it with a headless CLI agent.

## Shape

```
job-queue/jobs/2026-10-16-smoke-test.md      job: who asked, which agent, the ask, deadline
        |  picked up by launchd or cron every N minutes
        v
headless run: claude -p "<task>" --permission-mode acceptEdits   (or codex exec, etc.)
        v
job-queue/results/2026-10-16-smoke-test.md   same filename tells the dispatcher it's done
job-queue/jobs/processed/2026-10-16-smoke-test.md   original archived
```

Name the folder `job-queue/`, not `inbox/`. People reliably read "inbox" as email and ask whether the agent is reading their mail. If you rename later, update the runner's path variables, any hardcoded paths in the scheduler config, and every doc that tells agents how to dispatch, in one pass, so nothing keeps writing to the old path.

## Runner essentials (zsh + launchd on macOS)

- `setopt null_glob` so an empty `jobs/*.md` glob doesn't error.
- A lock file holding the runner's PID, checked with `kill -0` before starting and removed by `trap ... EXIT`. This prevents overlapping runs when one job outlasts the interval.
- Skip a job if `results/<same-name>.md` already exists. That makes reruns (including launchd's `RunAtLoad`) safe.
- Optional per-job model tier: a `- model: haiku|sonnet|opus` line in the job file, read with `grep -im1 '^- *model:'` and passed as `--model`.
- The worker prompt says: if blocked, still write the result file and explain what's blocking. Without that, a stuck job retries forever with nothing visible.
- launchd plist: `StartInterval` in seconds plus `RunAtLoad`, and `StandardErrorPath` pointed at a log you can tail.
- Jobs that would send, publish, delete, or spend money get written up as a draft in the result file, not executed. A headless worker has nobody watching to catch a bad send.

## Trap 1: macOS privacy (TCC) silently blocks cloud-synced folders

A launchd job running `/bin/zsh` can be denied read access to `~/Library/CloudStorage/` with no prompt and no error naming the cause. The script exits 0, but the job loop matches zero files, even though `ls` in Terminal shows them. Terminal has Full Disk Access; the launchd process doesn't inherit it.

Fix: System Settings > Privacy & Security > Full Disk Access, add the binary launchd actually runs (check `ProgramArguments[0]` in the plist, often `/bin/zsh`). TCC is checked per process start, so the next tick picks it up with no reboot.

Until it's granted, keep the queue folder outside CloudStorage, or run that lane as a cloud scheduled task that reads Drive through an API connector.

This is a security setting, so the user grants it. Driving System Settings with a computer-use tool is unreliable here: clicks on the `+` in the Full Disk Access pane can report success while the file picker never opens, because macOS wants real foreground input on security dialogs. After one or two tries, give the user the exact clicks (`+`, Cmd+Shift+G, type `/bin/zsh`, Open, toggle on).

Computer-use tools themselves usually need two separate grants, Accessibility and Screen Recording. Screen Recording alone gives screenshots but zero interactable elements or the wrong frontmost app.

## Trap 2: stale CLI auth returns 401 while status says logged in

If `claude -p` fails with a 401 while `claude auth status` says logged in with a valid token, duplicate or stale credential entries in the macOS Keychain usually disagree with what `auth status` reads. Fix: `claude auth logout`, then an interactive `claude auth login` that the user completes in a browser. Prove it before retesting the queue:

```bash
claude -p "reply with the word PONG only" < /dev/null
```

Expect the literal word back. Retrying the runner without re-auth just fails again.

## Trap 3: sync races eat freshly written job files

A job file written into a Drive-synced folder can vanish before any poller sees it, lost to a sync race. Before waiting on a tick, `ls` the file a few seconds after writing. If it's gone, recreate it and check again. Don't blame the runner for a file it never saw.

## Proving the loop

A manual run proves the script. It doesn't prove the scheduler, because traps 1 and 2 only show up under launchd.

1. Run the worker directly (`/bin/zsh /path/to/runner.sh`) and confirm a queued job produces a result.
2. Drop a new job, confirm the file persists, then let a real tick pick it up. `launchctl kickstart -k gui/$UID/<label>` forces one, but it may hit an approval gate. If it does, wait for the natural tick instead of working around the gate.
3. The loop is proven when a job dropped in a normal session is picked up by an unforced tick and produces a result with no manual help.

## Pick the cadence on purpose

A 10-minute poll is a fine default for getting the pipeline working. Most queues are bursty, so once it works, ask the user which they want: a longer interval (urgency is low), an event-driven trigger (the dispatcher runs the worker right after writing a job), or keeping the short poll because near-real-time matters. The interval that proved the pipeline isn't automatically the one that should ship.
