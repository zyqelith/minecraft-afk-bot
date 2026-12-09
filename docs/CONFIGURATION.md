# Configuration Guide

Complete reference for all configuration options in `bot.py`. Every setting is documented with examples and use cases.

## Table of Contents

- [Server Settings](#server-settings)
- [Authentication](#authentication)
- [Version Selection](#version-selection)
- [AFK Behavior](#afk-behavior)
- [Connection Settings](#connection-settings)
- [Advanced Settings](#advanced-settings)
- [Example Configurations](#example-configurations)

---

## Server Settings

### HOST

```python
HOST = "bagelsmp.com"
```

The Minecraft server hostname or IP address.

**Examples:**
```python
HOST = "play.example.com"     # Domain name
HOST = "192.168.1.100"        # Local IP
HOST = "localhost"            # Local server
HOST = "mc.hypixel.net"       # Public server (if offline-mode)
```

**Notes:**
- Do not include `minecraft://` or port in the hostname
- IPv6 addresses are supported: `HOST = "::1"`

---

### PORT

```python
PORT = 25565
```

The server port number.

**Examples:**
```python
PORT = 25565    # Default Minecraft port
PORT = 25566    # Alternative port
PORT = 12345    # Custom port
```

**Notes:**
- When `PORT = 25565` and `USE_SRV = True`, the bot will attempt SRV lookup
- Valid range: 1-65535

---

### USE_SRV

```python
USE_SRV = True
```

Enable automatic DNS SRV record lookup.

**How it works:**
1. Bot queries `_minecraft._tcp.<HOST>` DNS record
2. If found, uses the returned hostname and port
3. Falls back to `HOST` and `PORT` if lookup fails

**Examples:**
```python
# With SRV record: _minecraft._tcp.play.example.com -> mc.example.com:25566
HOST = "play.example.com"
PORT = 25565
USE_SRV = True
# Result: Connects to mc.example.com:25566
```

**When to disable:**
- Server doesn't have SRV record
- DNS lookup is slow or failing
- You want to connect to a specific IP directly

---

## Authentication

### NAME

```python
NAME = "YourUsername"
```

The bot's Minecraft username.

**Rules:**
- 3-16 characters
- Letters, numbers, underscores only
- Must be unique on the server

**Examples:**
```python
NAME = "AFKBot"
NAME = "Player_123"
NAME = "MyAltAccount"
```

**Notes:**
- For offline-mode servers, any valid username works
- The bot generates an offline UUID: `MD5("OfflinePlayer:" + NAME)`
- If another player with the same name joins, you may get kicked

---

### PASSWORD

```python
PASSWORD = "your_password"
```

The server password sent via `/login` command after spawning.

**Examples:**
```python
PASSWORD = "secret123"        # Simple password
PASSWORD = "MyP@ssw0rd!"      # Complex password
PASSWORD = ""                  # No password (skip login)
```

**Notes:**
- Leave empty if server doesn't require login
- Password is sent as plain text in chat command
- Never commit real passwords to version control

---

### LOGIN_DELAY

```python
LOGIN_DELAY = 3.0
```

Seconds to wait after spawning before sending `/login`.

**Examples:**
```python
LOGIN_DELAY = 1.0    # Fast server
LOGIN_DELAY = 3.0    # Default
LOGIN_DELAY = 5.0    # Slow server or auth plugin
LOGIN_DELAY = 10.0   # Very slow server
```

**When to increase:**
- Bot gets "Please login" message after sending `/login`
- Server has slow auth plugin
- Bot spawns before fully loaded

---

## Version Selection

### VERSION

```python
VERSION = "26.3"
```

Minecraft protocol version. Must match your server.

**Supported Versions:**

| Value | Protocol | Release |
|-------|----------|---------|
| `1.21.11` | 774 | Latest 1.21.x |
| `26.1` | 775 | 26.x series |
| `26.2` | 776 | 26.x series |
| `26.3` | 777 | Latest 26.x |

**Examples:**
```python
VERSION = "1.21.11"   # For 1.21.11 servers
VERSION = "26.3"      # For 26.3 servers
```

**How to find your server version:**
1. Check server MOTD in server list
2. Ask server admin
3. Try connecting — wrong version usually shows an error

---

## AFK Behavior

### MIN_GAP / MAX_GAP

```python
MIN_GAP = 4.0
MAX_GAP = 10.0
```

Random interval range (in seconds) between AFK actions.

**How it works:**
- Bot picks random value: `random.uniform(MIN_GAP, MAX_GAP)`
- After each action, waits that random interval
- Actions alternate between jump and look

**Examples:**
```python
# Frequent activity (avoid strict AFK detection)
MIN_GAP = 2.0
MAX_GAP = 5.0

# Normal activity (default)
MIN_GAP = 4.0
MAX_GAP = 10.0

# Minimal activity (low profile)
MIN_GAP = 30.0
MAX_GAP = 60.0

# Very minimal (just stay connected)
MIN_GAP = 60.0
MAX_GAP = 120.0
```

**Recommendations:**
| Server Type | MIN_GAP | MAX_GAP |
|-------------|---------|---------|
| Strict anti-AFK | 2.0 | 5.0 |
| Normal | 4.0 | 10.0 |
| Relaxed | 15.0 | 30.0 |
| Just presence | 60.0 | 120.0 |

---

### JUMP

```python
JUMP = True
```

Enable random jumping as an AFK action.

**Behavior:**
- When `True`: 45% chance to jump, 55% chance to look
- When `False`: Always look around

**Examples:**
```python
JUMP = True     # Enable jumping
JUMP = False    # Only look around
```

**When to disable:**
- Server detects jumping as bot behavior
- You're in a dangerous location (near lava, void)
- You want minimal movement

---

### VIEW_DISTANCE

```python
VIEW_DISTANCE = 32
```

Client view distance in chunks sent to server.

**Examples:**
```python
VIEW_DISTANCE = 2     # Minimal (reduce bandwidth)
VIEW_DISTANCE = 8     # Low
VIEW_DISTANCE = 16    # Medium
VIEW_DISTANCE = 32    # Maximum (default)
```

**Trade-offs:**
| Value | Bandwidth | AFK Detection |
|-------|-----------|---------------|
| 2-4 | Lowest | May seem bot-like |
| 8-16 | Medium | Normal |
| 32 | Highest | Most human-like |

**Notes:**
- Higher values = more chunk data = more bandwidth
- Some servers may kick for very low view distance
- 32 is the maximum the protocol allows

---

## Connection Settings

### RECONNECT

```python
RECONNECT = 1
```

Base reconnect delay in seconds. Uses exponential backoff.

**Backoff formula:**
```
delay = min(300, RECONNECT * failures)
```

**Examples with RECONNECT = 1:**
| Failure # | Delay |
|-----------|-------|
| 1 | 1s |
| 2 | 2s |
| 3 | 3s |
| 4 | 4s |
| 5+ | 5s, 6s, ... up to 300s |

**Examples:**
```python
RECONNECT = 1     # Quick reconnect (default)
RECONNECT = 5     # Slower reconnect
RECONNECT = 30    # Very patient
```

---

### QUIET

```python
QUIET = False
```

Suppress chat messages and AFK action logs.

**Examples:**
```python
QUIET = False   # Log everything (default)
QUIET = True    # Minimal logging
```

**What's suppressed when `True`:**
- `[chat]` messages
- `afk action: jump` / `afk action: look`

**What's still logged:**
- Connection events
- Errors and disconnects
- Spawn/death events

---

## Advanced Settings

These settings rarely need modification. Change only if you know what you're doing.

### CHUNKS_PER_TICK

```python
CHUNKS_PER_TICK = 8.0
```

Fallback chunk acknowledgment rate when adaptive calculation fails.

**Default:** `8.0` — Works for most connections

---

### IO_BLOCK

```python
IO_BLOCK = 16384
```

Socket read buffer size in bytes.

**Default:** `16384` (16 KB) — Good balance of memory and performance

---

### MAX_HEADER

```python
MAX_HEADER = 262144
```

Maximum control packet size in bytes.

**Default:** `262144` (256 KB) — Prevents memory exhaustion from malformed packets

---

### MAX_BORING

```python
MAX_BORING = 8388608
```

Maximum skippable packet size in bytes.

**Default:** `8388608` (8 MB) — Large enough for chunk data

---

### MAX_LOG

```python
MAX_LOG = 262144
```

Log file size in bytes before rotation.

**Default:** `262144` (256 KB)

**Examples:**
```python
MAX_LOG = 1048576   # 1 MB logs
MAX_LOG = 65536     # 64 KB logs (more frequent rotation)
```

---

### LOG_BACKUPS

```python
LOG_BACKUPS = 1
```

Number of rotated log files to keep.

**Default:** `1` — Keeps `afk.log` and `afk.log.1`

**Examples:**
```python
LOG_BACKUPS = 0   # No backups (delete old logs)
LOG_BACKUPS = 3   # Keep 3 backups
LOG_BACKUPS = 7   # Keep a week of logs
```

---

### TICK

```python
TICK = 0.05
```

Main loop tick interval in seconds.

**Default:** `0.05` (50ms = 20 ticks/second, matching Minecraft)

**Warning:** Don't change unless you understand the implications. Lower values = higher CPU usage.

---

## Example Configurations

### Basic Setup

```python
HOST = "play.example.com"
PORT = 25565
NAME = "AFKBot"
PASSWORD = "secret123"
VERSION = "26.3"
```

### Minimal Activity (Low Profile)

```python
HOST = "play.example.com"
NAME = "QuietBot"
PASSWORD = "secret123"

MIN_GAP = 30.0
MAX_GAP = 60.0
JUMP = False
QUIET = True
VIEW_DISTANCE = 8
```

### High Activity (Avoid Strict AFK Detection)

```python
HOST = "play.example.com"
NAME = "ActiveBot"
PASSWORD = "secret123"

MIN_GAP = 2.0
MAX_GAP = 5.0
JUMP = True
VIEW_DISTANCE = 32
```

### Local Testing Server

```python
HOST = "localhost"
PORT = 25565
NAME = "TestBot"
PASSWORD = ""
VERSION = "26.3"
USE_SRV = False
QUIET = False
```

### Slow/Unstable Connection

```python
HOST = "play.example.com"
NAME = "PatientBot"
PASSWORD = "secret123"

RECONNECT = 5
LOGIN_DELAY = 10.0
MIN_GAP = 10.0
MAX_GAP = 20.0
```

### Multiple Bots (Different Directories)

**Bot 1 (`bot1/bot.py`):**
```python
NAME = "AFKBot1"
PASSWORD = "password1"
```

**Bot 2 (`bot2/bot.py`):**
```python
NAME = "AFKBot2"
PASSWORD = "password2"
```

Run each from its own directory for separate log files.
