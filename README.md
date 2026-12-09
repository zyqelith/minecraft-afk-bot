# Minecraft AFK Bot

[![Python Check](https://github.com/zyqelith/minecraft-afk-bot/actions/workflows/python-check.yml/badge.svg)](https://github.com/zyqelith/minecraft-afk-bot/actions/workflows/python-check.yml)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Python 3.8+](https://img.shields.io/badge/python-3.8+-blue.svg)](https://www.python.org/downloads/)
[![Zero Dependencies](https://img.shields.io/badge/dependencies-zero-brightgreen.svg)](https://github.com/zyqelith/minecraft-afk-bot)

A lightweight, zero-dependency Python bot that keeps your Minecraft account online and active on offline-mode servers. Built with raw socket programming — no external libraries required.

## Documentation

- [Configuration Guide](docs/CONFIGURATION.md) — All settings explained
- [Protocol Implementation](docs/PROTOCOL.md) — Technical details
- [Troubleshooting](docs/TROUBLESHOOTING.md) — Common issues and solutions
- [FAQ](docs/FAQ.md) — Frequently asked questions

## Features

- **Zero dependencies** — Pure Python 3 standard library
- **Multi-version support** — 1.21.11, 26.1, 26.2, 26.3
- **Auto-reconnect** — Exponential backoff on disconnect
- **AFK actions** — Random jumping and looking around
- **Auto-login** — Sends `/login` command after spawn
- **Auto-respawn** — Detects death and respawns automatically
- **Setback loop detection** — Reconnects if stuck in teleport loops
- **SRV record lookup** — Automatic server address resolution
- **Log rotation** — Automatic log file management
- **Chunk batch acknowledgment** — Adaptive rate based on network conditions

## Requirements

- Python 3.8+
- Offline-mode Minecraft server (no Microsoft authentication)

## Quick Start

1. Clone the repository:
   ```bash
   git clone https://github.com/zyqelith/minecraft-afk-bot.git
   cd minecraft-afk-bot
   ```

2. Edit `bot.py` and configure your settings:
   ```python
   HOST = "your-server.com"
   PORT = 25565
   NAME = "YourUsername"
   PASSWORD = "your_server_password"
   VERSION = "26.3"
   ```

3. Run the bot:
   ```bash
   python bot.py
   ```

## Configuration

| Setting | Default | Description |
|---------|---------|-------------|
| `HOST` | `bagelsmp.com` | Server hostname |
| `PORT` | `25565` | Server port |
| `NAME` | `""` | Bot username |
| `PASSWORD` | `""` | Server login password |
| `VERSION` | `26.3` | Minecraft version |
| `MIN_GAP` | `4.0` | Minimum seconds between AFK actions |
| `MAX_GAP` | `10.0` | Maximum seconds between AFK actions |
| `RECONNECT` | `1` | Base reconnect delay in seconds |
| `LOGIN_DELAY` | `3.0` | Delay before sending `/login` |
| `VIEW_DISTANCE` | `32` | Client view distance |
| `JUMP` | `True` | Enable random jumping |
| `USE_SRV` | `True` | Enable SRV record lookup |
| `QUIET` | `False` | Suppress chat messages in logs |

## Supported Versions

| Version | Protocol |
|---------|----------|
| 1.21.11 | 774 |
| 26.1 | 775 |
| 26.2 | 776 |
| 26.3 | 777 |

## How It Works

The bot implements the Minecraft Java Edition protocol directly over TCP sockets:

1. **Handshake** — Sends protocol version and server address
2. **Login** — Authenticates with offline-mode UUID
3. **Configuration** — Handles server configuration phase
4. **Play** — Maintains connection with keep-alives and AFK actions

## Logging

Logs are written to `afk.log` in the script directory with automatic rotation at 256 KB.

## Disclaimer

This bot is designed for offline-mode servers only. It does not support Microsoft/Mojang authentication. Use responsibly and in accordance with server rules.

## License

MIT License — see [LICENSE](LICENSE) for details.
