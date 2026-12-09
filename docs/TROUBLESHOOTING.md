# Troubleshooting

Common issues and solutions.

## Connection Issues

### "Server is online-mode; Microsoft authentication is required"

**Cause:** The server has `online-mode=true` in `server.properties`.

**Solution:** This bot only supports offline-mode servers. Ask the server admin to set `online-mode=false`, or use a different bot that supports Microsoft authentication.

### "Connection refused" or "Connection timed out"

**Causes:**
- Server is offline
- Wrong hostname or port
- Firewall blocking connection

**Solutions:**
1. Verify server is online: `ping <hostname>`
2. Check port is correct
3. Try disabling SRV lookup: `USE_SRV = False`
4. Check firewall settings

### "Setback loop persists -> reconnect"

**Cause:** Server keeps teleporting the bot back (anti-AFK plugin).

**Solutions:**
1. Increase `MIN_GAP` and `MAX_GAP` for less frequent actions
2. Disable jumping: `JUMP = False`
3. Ask server admin about AFK policies

## Login Issues

### Bot doesn't login automatically

**Causes:**
- Wrong password
- Server uses different login command
- Login delay too short

**Solutions:**
1. Verify `PASSWORD` is correct
2. Check if server uses `/login` or `/l` or `/auth`
3. Increase `LOGIN_DELAY` to `5.0` or higher

### "Invalid session" or kicked immediately

**Cause:** Username is already in use or server has auth plugin issues.

**Solutions:**
1. Use a unique username
2. Wait a few minutes and retry
3. Check server logs for details

## Behavior Issues

### Bot gets kicked for inactivity

**Solutions:**
1. Decrease `MIN_GAP` and `MAX_GAP` (more frequent actions)
2. Enable jumping: `JUMP = True`
3. Increase `VIEW_DISTANCE`

### Bot dies repeatedly

**Causes:**
- Spawned in dangerous location
- Server has damage at spawn

**Solutions:**
1. The bot auto-respawns; check logs for death messages
2. If stuck in death loop, it will reconnect after 12 seconds

### High CPU usage

**Cause:** The 50ms tick loop is normal, but packet processing can spike.

**Solutions:**
1. This is usually normal for raw socket handling
2. Reduce `VIEW_DISTANCE` to decrease chunk data
3. Enable `QUIET = True` to reduce logging

## Logging

### Log file location

Logs are written to `afk.log` in the same directory as `bot.py`.

### Log rotation

- Rotates at 256 KB
- Keeps 1 backup (`afk.log.1`)
- Older logs are deleted

### Reading logs

```bash
# Follow logs in real-time (Linux/macOS)
tail -f afk.log

# Follow logs (Windows PowerShell)
Get-Content afk.log -Wait -Tail 20
```

## Getting Help

If your issue isn't covered:

1. Check [existing issues](https://github.com/zyqelith/minecraft-afk-bot/issues)
2. Open a [new issue](https://github.com/zyqelith/minecraft-afk-bot/issues/new/choose) with:
   - Python version
   - Operating system
   - Server version
   - Relevant log excerpts (remove passwords!)
