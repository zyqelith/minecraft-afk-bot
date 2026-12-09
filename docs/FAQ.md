# Frequently Asked Questions

Quick answers to common questions. For detailed help, see [Troubleshooting](TROUBLESHOOTING.md).

## Table of Contents

- [General](#general)
- [Technical](#technical)
- [Configuration](#configuration)
- [Troubleshooting](#troubleshooting)
- [Contributing](#contributing)

---

## General

### What is this bot?

A lightweight Python script that keeps your Minecraft account online on offline-mode servers. It performs random actions (jumping, looking around) to avoid AFK kicks.

### Does it work with Microsoft/Mojang accounts?

**No.** This bot only supports offline-mode servers (`online-mode=false`). It does not implement Microsoft authentication.

### Is it allowed on servers?

**Check your server's rules.** Some servers prohibit bots or AFK accounts. Use responsibly. The authors are not responsible for bans.

### Does it need any dependencies?

**No!** Pure Python 3 standard library. Just `python bot.py` and you're running. No `pip install` needed.

### Is it safe to use?

The bot itself is safe — it's just socket programming. However:
- Your password is stored in plain text in `bot.py`
- Only use on trusted servers
- Never share your configured `bot.py` with passwords

---

## Technical

### What Python version do I need?

**Python 3.9 or higher.** Tested on 3.9, 3.10, 3.11, 3.12, and 3.13.

### What Minecraft versions are supported?

| Version | Protocol |
|---------|----------|
| 1.21.11 | 774 |
| 26.1 | 775 |
| 26.2 | 776 |
| 26.3 | 777 |

### Can I run multiple bots?

**Yes**, but each needs:
- A unique username
- Its own directory (for separate log files)

**Example:**
```
bots/
├── bot1/
│   ├── bot.py  (NAME = "Bot1")
│   └── afk.log
├── bot2/
│   ├── bot.py  (NAME = "Bot2")
│   └── afk.log
```

### How much bandwidth does it use?

**Minimal.** Typically a few KB/s. The bot skips most packet data and only processes essential packets.

**To reduce further:**
```python
VIEW_DISTANCE = 4
```

### How much CPU/RAM does it use?

- **CPU:** Low — mostly waiting for network I/O
- **RAM:** ~20-50 MB depending on view distance

### Can it move around or interact with the world?

**No.** The bot only:
- Jumps in place
- Looks around
- Responds to teleports
- Auto-respawns

It **cannot**:
- Walk, mine, build
- Interact with entities
- Use inventory
- Respond to chat commands

### Does it work on all operating systems?

**Yes.** Windows, Linux, macOS — anywhere Python 3.9+ runs.

---

## Configuration

### How do I change the AFK action frequency?

Edit `MIN_GAP` and `MAX_GAP` in `bot.py`:

```python
MIN_GAP = 4.0   # Minimum seconds between actions
MAX_GAP = 10.0  # Maximum seconds between actions
```

**Recommendations:**
- Strict anti-AFK: `2.0` - `5.0`
- Normal: `4.0` - `10.0`
- Low profile: `30.0` - `60.0`

### How do I disable jumping?

```python
JUMP = False
```

The bot will only look around.

### How do I reduce log spam?

```python
QUIET = True
```

This suppresses chat messages and AFK action logs.

### How do I change the login command?

Find this line in `bot.py`:
```python
self.send(self.v["s"]["chat_cmd"], st("login " + PASSWORD))
```

Change `"login "` to your server's command:
```python
st("l " + PASSWORD)      # For /l
st("auth " + PASSWORD)   # For /auth
```

### What if my server doesn't need a password?

Leave it empty:
```python
PASSWORD = ""
```

The bot will still send `/login ` (with empty password). To skip login entirely, you'd need to modify the code.

---

## Troubleshooting

### The bot keeps disconnecting

**Check the logs** in `afk.log`. Common causes:

| Error | Solution |
|-------|----------|
| `no data from server` | Network issue or server restart |
| `setback loop` | Anti-AFK plugin — reduce activity |
| `online-mode` | Server requires Microsoft auth |
| `kicked` | Check kick reason in logs |

### It says "online-mode" error

The server requires Microsoft authentication. This bot doesn't support that.

**Options:**
1. Find an offline-mode server
2. Ask admin to disable online-mode (not recommended for public servers)
3. Use a different bot with Microsoft auth support

### The bot doesn't respond to chat commands

**This is expected.** The bot only logs chat, it doesn't respond. It's designed for AFK presence, not interaction.

### Bot gets kicked immediately

**Possible causes:**
1. Username already in use
2. Wrong protocol version
3. Server whitelist
4. IP ban

**Check logs** for the specific kick reason.

### Bot doesn't login

1. **Check password** is correct
2. **Increase delay:** `LOGIN_DELAY = 5.0`
3. **Check command** — some servers use `/l` instead of `/login`

---

## Contributing

### Can I add features?

**Yes!** See [CONTRIBUTING.md](../CONTRIBUTING.md).

**Guidelines:**
- Keep zero-dependency philosophy
- Test on local offline-mode server
- Follow existing code style

### Can I use this code in my project?

**Yes**, it's MIT licensed. See [LICENSE](../LICENSE).

### How do I report bugs?

Use the [Bug Report template](https://github.com/zyqelith/minecraft-afk-bot/issues/new?template=bug_report.yml).

Include:
- Python version
- OS
- Server version
- Log excerpts (remove passwords!)

### How do I request features?

Use the [Feature Request template](https://github.com/zyqelith/minecraft-afk-bot/issues/new?template=feature_request.yml).

**Note:** Features requiring external dependencies or Microsoft auth won't be added.

---

## Still Have Questions?

- 📖 Check [Troubleshooting Guide](TROUBLESHOOTING.md)
- 📖 Check [Configuration Guide](CONFIGURATION.md)
- 💬 [Open a Discussion](https://github.com/zyqelith/minecraft-afk-bot/discussions)
- ❓ [Ask a Question](https://github.com/zyqelith/minecraft-afk-bot/issues/new?template=question.yml)
