# Troubleshooting Guide

Comprehensive solutions for common issues. If your problem isn't covered, [open an issue](https://github.com/zyqelith/minecraft-afk-bot/issues/new/choose).

## Table of Contents

- [Connection Issues](#connection-issues)
- [Login Issues](#login-issues)
- [Behavior Issues](#behavior-issues)
- [Performance Issues](#performance-issues)
- [Logging](#logging)
- [Getting Help](#getting-help)

---

## Connection Issues

### "Server is online-mode; Microsoft authentication is required"

**Cause:** The server has `online-mode=true` in `server.properties`.

**Explanation:** This bot only supports offline-mode servers. Online-mode requires Microsoft/Mojang authentication which is not implemented.

**Solutions:**
1. Ask the server admin to set `online-mode=false` (not recommended for public servers)
2. Use a different bot that supports Microsoft authentication
3. Find an offline-mode server

---

### "Connection refused" or "Connection timed out"

**Causes:**
- Server is offline
- Wrong hostname or port
- Firewall blocking connection
- DNS resolution failure

**Diagnostic Steps:**

1. **Check if server is online:**
   ```bash
   ping your-server.com
   ```

2. **Test port connectivity:**
   ```bash
   # Linux/macOS
   nc -zv your-server.com 25565

   # Windows PowerShell
   Test-NetConnection -ComputerName your-server.com -Port 25565
   ```

3. **Try disabling SRV lookup:**
   ```python
   USE_SRV = False
   ```

4. **Check firewall:**
   - Windows: Allow Python in Windows Defender Firewall
   - Linux: Check `iptables` or `ufw`
   - Router: Ensure outbound connections are allowed

---

### "Setback loop persists -> reconnect"

**Cause:** Server keeps teleporting the bot back to the same location (anti-AFK plugin).

**Explanation:** The bot detects 6+ teleports within 1 second as a setback loop. After 4 consecutive loops, it reconnects.

**Solutions:**

1. **Reduce AFK activity:**
   ```python
   MIN_GAP = 15.0
   MAX_GAP = 30.0
   ```

2. **Disable jumping:**
   ```python
   JUMP = False
   ```

3. **Ask server admin** about AFK policies and whitelist options

---

### Frequent disconnections

**Causes:**
- Unstable network
- Server restarting
- Anti-bot plugins
- Protocol version mismatch

**Solutions:**

1. **Check server version matches:**
   ```python
   VERSION = "26.3"  # Must match your server
   ```

2. **Increase reconnect delay:**
   ```python
   RECONNECT = 5  # Wait longer between attempts
   ```

3. **Check logs** for specific error messages

---

## Login Issues

### Bot doesn't login automatically

**Symptoms:** Bot connects but stays in login area or gets kicked for not logging in.

**Causes:**
- Wrong password
- Server uses different login command
- Login delay too short
- Auth plugin not ready

**Solutions:**

1. **Verify password:**
   ```python
   PASSWORD = "your_actual_password"
   ```

2. **Increase login delay:**
   ```python
   LOGIN_DELAY = 5.0  # Or higher
   ```

3. **Check login command:**
   - Default: `/login <password>`
   - Some servers use `/l <password>` or `/auth <password>`
   - Modify `bot.py` if needed:
   ```python
   self.send(self.v["s"]["chat_cmd"], st("l " + PASSWORD))  # For /l command
   ```

---

### "Invalid session" or kicked immediately

**Causes:**
- Username already in use
- Server has auth plugin issues
- IP banned

**Solutions:**

1. **Use a unique username:**
   ```python
   NAME = "UniqueBotName123"
   ```

2. **Wait and retry** — Sometimes temporary issue

3. **Check server logs** for specific kick reason

---

## Behavior Issues

### Bot gets kicked for inactivity

**Cause:** Server's AFK detection is more aggressive than bot's activity.

**Solutions:**

1. **Increase activity frequency:**
   ```python
   MIN_GAP = 2.0
   MAX_GAP = 5.0
   ```

2. **Enable jumping:**
   ```python
   JUMP = True
   ```

3. **Increase view distance:**
   ```python
   VIEW_DISTANCE = 32
   ```

---

### Bot dies repeatedly

**Causes:**
- Spawned in dangerous location
- Server has damage at spawn
- Mobs attacking

**What happens:**
1. Bot detects death (health ≤ 0)
2. Waits 1.5 seconds
3. Sends respawn command
4. If stuck dead for 12 seconds, reconnects

**Solutions:**
- This is usually self-healing
- Check logs for death patterns
- Consider asking admin for safe spawn location

---

### Bot doesn't respond to chat

**This is expected behavior.** The bot only logs chat messages, it doesn't respond.

**To see chat in logs:**
```python
QUIET = False
```

---

## Performance Issues

### High CPU usage

**Cause:** The 50ms tick loop and packet processing.

**This is usually normal** for raw socket handling.

**Solutions:**

1. **Reduce view distance:**
   ```python
   VIEW_DISTANCE = 8
   ```

2. **Enable quiet mode:**
   ```python
   QUIET = True
   ```

3. **Check for other processes** consuming CPU

---

### High memory usage

**Cause:** Packet buffering, especially with high view distance.

**Solutions:**

1. **Reduce view distance:**
   ```python
   VIEW_DISTANCE = 8
   ```

2. **Restart bot periodically** if memory grows over time

---

### High bandwidth usage

**Cause:** Chunk data from high view distance.

**Solutions:**

1. **Reduce view distance:**
   ```python
   VIEW_DISTANCE = 4  # Minimum useful
   ```

2. **Note:** The bot already skips most packet data to minimize bandwidth

---

## Logging

### Log file location

Logs are written to `afk.log` in the same directory as `bot.py`.

### Log rotation

| Setting | Default | Description |
|---------|---------|-------------|
| `MAX_LOG` | 262144 | Rotate at 256 KB |
| `LOG_BACKUPS` | 1 | Keep 1 backup |

**Files:**
- `afk.log` — Current log
- `afk.log.1` — Previous log (backup)

### Reading logs

```bash
# Linux/macOS - follow in real-time
tail -f afk.log

# Windows PowerShell - follow in real-time
Get-Content afk.log -Wait -Tail 20

# Search for errors
grep -i "error\|disconnect\|kick" afk.log
```

### Common log messages

| Message | Meaning |
|---------|---------|
| `connecting ...` | Attempting connection |
| `login ok` | Authentication successful |
| `spawned at ...` | Bot is in the world |
| `sent /login` | Login command sent |
| `afk action: jump` | Performed jump |
| `afk action: look` | Performed look |
| `disconnected: ...` | Connection lost |
| `reconnect in ...` | Waiting to reconnect |

---

## Getting Help

If your issue isn't covered:

### Before Opening an Issue

1. **Search existing issues:** https://github.com/zyqelith/minecraft-afk-bot/issues
2. **Check the FAQ:** [docs/FAQ.md](FAQ.md)
3. **Review configuration:** [docs/CONFIGURATION.md](CONFIGURATION.md)

### Opening an Issue

Use the [Bug Report template](https://github.com/zyqelith/minecraft-afk-bot/issues/new?template=bug_report.yml) and include:

1. **Python version:** `python --version`
2. **Operating system:** Windows 11, Ubuntu 22.04, etc.
3. **Server version:** 1.21.11, 26.3, etc.
4. **Configuration:** Relevant settings (remove passwords!)
5. **Log excerpts:** With timestamps, showing the issue
6. **Steps to reproduce:** Numbered list

### Example Good Issue

```
Title: Bot disconnects every 5 minutes with "no data from server"

Environment:
- Python 3.11.5
- Windows 11
- Server version 26.3

Configuration:
- VIEW_DISTANCE = 32
- MIN_GAP = 4.0
- MAX_GAP = 10.0

Steps:
1. Start bot
2. Wait 5 minutes
3. Bot disconnects

Logs:
17:30:45 connecting example.com 25565 as TestBot
17:30:48 spawned at 100.0 64.0 200.0
17:35:48 disconnected: ConnectionError('no data from server 40s -> reconnect')
```
