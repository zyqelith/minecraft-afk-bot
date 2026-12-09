# Configuration Guide

Complete reference for all configuration options in `bot.py`.

## Server Settings

### HOST

```python
HOST = "bagelsmp.com"
```

The Minecraft server hostname or IP address.

### PORT

```python
PORT = 25565
```

The server port. Default Minecraft port is `25565`.

### USE_SRV

```python
USE_SRV = True
```

Enable automatic SRV record lookup. When enabled and port is `25565`, the bot will query DNS for `_minecraft._tcp.<host>` to find the actual server address.

## Authentication

### NAME

```python
NAME = "YourUsername"
```

The bot's Minecraft username. For offline-mode servers, this can be any valid username.

### PASSWORD

```python
PASSWORD = "your_password"
```

The server password sent via `/login` command after spawning. Leave empty if the server doesn't require login.

### LOGIN_DELAY

```python
LOGIN_DELAY = 3.0
```

Seconds to wait after spawning before sending `/login`. Increase if the server is slow to register your join.

## Version

### VERSION

```python
VERSION = "26.3"
```

Minecraft protocol version. Supported values:

| Value | Protocol |
|-------|----------|
| `1.21.11` | 774 |
| `26.1` | 775 |
| `26.2` | 776 |
| `26.3` | 777 |

## AFK Behavior

### MIN_GAP / MAX_GAP

```python
MIN_GAP = 4.0
MAX_GAP = 10.0
```

Random interval range (in seconds) between AFK actions. The bot picks a random value between these bounds.

### JUMP

```python
JUMP = True
```

Enable random jumping. When enabled, there's a 45% chance the bot will jump instead of looking around.

### VIEW_DISTANCE

```python
VIEW_DISTANCE = 32
```

Client view distance in chunks. Higher values may reduce server kicks for inactivity but increase bandwidth.

## Connection

### RECONNECT

```python
RECONNECT = 1
```

Base reconnect delay in seconds. Actual delay uses exponential backoff: `RECONNECT * failures`, capped at 300 seconds.

### QUIET

```python
QUIET = False
```

Suppress chat messages and AFK action logs. Useful for cleaner log files.

## Advanced Settings

These settings rarely need modification:

| Setting | Default | Description |
|---------|---------|-------------|
| `CHUNKS_PER_TICK` | `8.0` | Fallback chunk acknowledgment rate |
| `IO_BLOCK` | `16384` | Socket read buffer size |
| `MAX_HEADER` | `262144` | Maximum control packet size |
| `MAX_BORING` | `8388608` | Maximum skippable packet size |
| `MAX_LOG` | `262144` | Log file size before rotation |
| `LOG_BACKUPS` | `1` | Number of rotated log files to keep |
| `TICK` | `0.05` | Main loop tick interval (50ms) |

## Example Configurations

### Basic Setup

```python
HOST = "play.example.com"
PORT = 25565
NAME = "AFKBot"
PASSWORD = "secret123"
VERSION = "26.3"
```

### Minimal Activity

```python
MIN_GAP = 30.0
MAX_GAP = 60.0
JUMP = False
QUIET = True
```

### High Activity

```python
MIN_GAP = 2.0
MAX_GAP = 5.0
JUMP = True
VIEW_DISTANCE = 32
```
