# rclone Google Drive mount on the VPS

Read this when setting up or repairing the Drive mount from step 3 of SKILL.md.

## How auth works

`rclone config` on the Mac runs a browser OAuth flow and stores a refresh token in rclone's config file (`rclone config file` prints the path). Copy that file to the VPS and rclone there authenticates with no browser. The refresh token lasts until you revoke it.

Leave client ID and secret blank to use rclone's shared app. If you hit Drive API rate limits, create your own OAuth client in Google Cloud Console and put its ID and secret in the remote. rclone's docs walk through it: https://rclone.org/drive/#making-your-own-client-id

## Wrapper script

Save as `/usr/local/bin/mount-gdrive.sh` and `chmod +x` it. It cleans up a dead mount before remounting, which is the fix for "Transport endpoint is not connected".

```bash
#!/bin/bash
set -e
MOUNT_POINT="/mnt/google-drive"
LOG_FILE="/var/log/rclone-gdrive.log"
AGENT_UID=1000   # uid of the user inside the agent container
AGENT_GID=1000

mkdir -p "$MOUNT_POINT"
echo "[$(date)] cleaning up old rclone mount" >> "$LOG_FILE"
pkill -9 -f "rclone mount gdrive" 2>/dev/null || true
sleep 2
fusermount -uz "$MOUNT_POINT" 2>/dev/null || umount "$MOUNT_POINT" 2>/dev/null || true
sleep 1

echo "[$(date)] starting rclone mount" >> "$LOG_FILE"
rclone mount gdrive: "$MOUNT_POINT" \
  --daemon \
  --vfs-cache-mode minimal \
  --allow-non-empty \
  --allow-other \
  --uid "$AGENT_UID" --gid "$AGENT_GID" \
  --log-level INFO \
  --log-file "$LOG_FILE"

sleep 3
if mount | grep -q "$MOUNT_POINT"; then
  echo "[$(date)] mount ok" >> "$LOG_FILE"
else
  echo "[$(date)] mount FAILED" >> "$LOG_FILE"
  exit 1
fi
```

`--allow-other` lets processes other than the mounting user (including Docker) see the files. It requires `user_allow_other` uncommented in `/etc/fuse.conf` when the mount runs as a non-root user.

## systemd unit

Save as `/etc/systemd/system/rclone-gdrive-mount.service`:

```ini
[Unit]
Description=Rclone Google Drive Mount
After=network-online.target
Wants=network-online.target

[Service]
Type=forking
User=<vps-user>
ExecStart=/usr/local/bin/mount-gdrive.sh
Restart=on-failure
RestartSec=10s
StandardOutput=journal
StandardError=journal

[Install]
WantedBy=multi-user.target
```

- `Type=forking` because `--daemon` sends rclone to the background.
- `Restart=on-failure` brings it back within 10 seconds if rclone crashes.
- `WantedBy=multi-user.target` starts it at boot.

If the agent container starts before the mount is ready, it sees an empty folder. Order them: add `After=rclone-gdrive-mount.service` to the unit that starts the container, or restart the container once the mount is up.

## Mount options

- `--vfs-cache-mode minimal`: caches recently opened files only. `off` makes every read hit Drive (slow). `writes` or `full` use more disk but behave better for apps that write files in place. Start with `minimal`; move to `writes` if the agent's file edits fail.
- `--allow-non-empty`: lets you mount over a folder that already has files, so a remount after a crash doesn't refuse.
- Use a dedicated mount point like `/mnt/google-drive`. Never mount over `/` or a home directory.

## Troubleshooting

**Mount is empty.** Check, in order:

```bash
ps aux | grep "rclone mount" | grep -v grep   # is it running?
rclone lsd gdrive: | head -5                   # does auth still work?
mount | grep google-drive                      # is it registered?
tail -50 /var/log/rclone-gdrive.log
```

**`invalid_grant` from rclone.** The refresh token was revoked or expired. Re-run `rclone config` on the Mac, reconnect the remote, copy the config file to the VPS again, and rerun the wrapper script.

**Slow reads or hangs.** Usually Drive API throttling. Check the log. Fixes: your own OAuth client (above), fewer files per folder, and avoiding big recursive listings.

**Large files time out through the mount.** Use `rclone copy` for one-off large transfers instead of reading through the mount.

**Typical timing.** First read of a file roughly half a second, cached reads much faster, writes one to two seconds to upload. A Mac edit reaching the VPS takes 30 to 60 seconds end to end.

## Security

- Config file at mode 600, owned by the mount user.
- Scope 1 (full Drive access) is the easy path. If the agent only needs one folder, create a remote scoped to that folder (`root_folder_id`) so a compromised server can't read the rest of the Drive.
- If you suspect the server is compromised, revoke rclone at myaccount.google.com/security first, then rotate the agent's other keys.
