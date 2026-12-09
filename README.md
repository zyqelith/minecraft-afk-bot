<div align="center">

# 🎮 Minecraft AFK Bot

[![Python Check](https://github.com/zyqelith/minecraft-afk-bot/actions/workflows/python-check.yml/badge.svg)](https://github.com/zyqelith/minecraft-afk-bot/actions/workflows/python-check.yml)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Python 3.9+](https://img.shields.io/badge/python-3.9+-blue.svg)](https://www.python.org/downloads/)
[![Zero Dependencies](https://img.shields.io/badge/dependencies-zero-brightgreen.svg)](https://github.com/zyqelith/minecraft-afk-bot)
[![GitHub stars](https://img.shields.io/github/stars/zyqelith/minecraft-afk-bot?style=social)](https://github.com/zyqelith/minecraft-afk-bot/stargazers)
[![GitHub issues](https://img.shields.io/github/issues/zyqelith/minecraft-afk-bot)](https://github.com/zyqelith/minecraft-afk-bot/issues)
[![GitHub last commit](https://img.shields.io/github/last-commit/zyqelith/minecraft-afk-bot)](https://github.com/zyqelith/minecraft-afk-bot/commits/main)

**A lightweight, zero-dependency Python bot that keeps your Minecraft account online 24/7**

Built with raw socket programming — no external libraries, no pip install, just pure Python.

[Features](#-features) • [Quick Start](#-quick-start) • [Documentation](#-documentation) • [Configuration](#%EF%B8%8F-configuration) • [FAQ](docs/FAQ.md) • [Contributing](CONTRIBUTING.md)

</div>

---

## 📖 Table of Contents

- [Overview](#-overview)
- [Features](#-features)
- [Requirements](#-requirements)
- [Quick Start](#-quick-start)
- [Configuration](#%EF%B8%8F-configuration)
- [Supported Versions](#-supported-versions)
- [How It Works](#-how-it-works)
- [Documentation](#-documentation)
- [Logging](#-logging)
- [Running as a Service](#-running-as-a-service)
- [Troubleshooting](#-troubleshooting)
- [FAQ](#-faq)
- [Contributing](#-contributing)
- [Security](#-security)
- [Disclaimer](#-disclaimer)
- [License](#-license)

---

## 🌟 Overview

Minecraft AFK Bot is a minimalist solution for keeping your account online on offline-mode Minecraft servers. Whether you need to keep a chunk loaded, maintain your position on a server, or simply stay connected, this bot handles it automatically.

**Why this bot?**

- 🪶 **Lightweight** — Single file, ~800 lines, no bloat
- 📦 **Zero dependencies** — Uses only Python standard library
- 🔄 **Self-healing** — Auto-reconnects, auto-respawns, handles setbacks
- 🎯 **Smart** — Adaptive chunk acknowledgment, setback loop detection
- 📝 **Well-documented** — Comprehensive guides and inline comments

---

## ✨ Features

### Core Features

| Feature | Description |
|---------|-------------|
| 🔌 **Zero Dependencies** | Pure Python 3 standard library — no `pip install` needed |
| 🌐 **Multi-Version Support** | Supports 1.21.11, 26.1, 26.2, 26.3 protocols |
| 🔄 **Auto-Reconnect** | Exponential backoff with configurable base delay |
| 🏃 **AFK Actions** | Random jumping and looking around to prevent kicks |
| 🔐 **Auto-Login** | Automatically sends `/login` command after spawning |
| 💀 **Auto-Respawn** | Detects death and respawns automatically |

### Advanced Features

| Feature | Description |
|---------|-------------|
| 🔁 **Setback Loop Detection** | Detects teleport loops and reconnects after 4 attempts |
| 🔍 **SRV Record Lookup** | Automatically resolves `_minecraft._tcp` DNS records |
| 📊 **Adaptive Chunk ACK** | Adjusts chunk acknowledgment rate based on network conditions |
| 📝 **Log Rotation** | Automatic log file rotation at 256 KB |
| 🤫 **Quiet Mode** | Suppress chat messages and AFK action logs |
| ⏱️ **Timeout Detection** | Reconnects if no data received for 40-60 seconds |

### What It Does

- ✅ Connects to offline-mode servers
- ✅ Maintains connection with keep-alive responses
- ✅ Performs random AFK actions (jump, look around)
- ✅ Confirms teleports and handles setbacks
- ✅ Acknowledges chunk batches adaptively
- ✅ Responds to pings and cookies
- ✅ Handles resource pack requests
- ✅ Logs chat messages (optional)

### What It Doesn't Do

- ❌ Microsoft/Mojang authentication (offline-mode only)
- ❌ Walking, mining, building, or world interaction
- ❌ Chat commands or responses
- ❌ Inventory management
- ❌ Entity interaction

---

## 📋 Requirements

| Requirement | Details |
|-------------|---------|
| **Python** | 3.9 or higher (tested on 3.9, 3.10, 3.11, 3.12, 3.13) |
| **Server** | Offline-mode Minecraft server (`online-mode=false`) |
| **OS** | Windows, Linux, macOS — anywhere Python runs |
| **Network** | Outbound TCP access to server port |

---

## 🚀 Quick Start

### 1. Clone the Repository

```bash
git clone https://github.com/zyqelith/minecraft-afk-bot.git
cd minecraft-afk-bot
```

### 2. Configure the Bot

Open `bot.py` in your editor and modify the configuration section:

```python
# Server Settings
HOST = "your-server.com"      # Server hostname or IP
PORT = 25565                   # Server port

# Authentication
NAME = "YourUsername"          # Bot's Minecraft username
PASSWORD = "your_password"     # Server login password (if required)

# Version
VERSION = "26.3"               # Match your server version
```

### 3. Run the Bot

```bash
python bot.py
```

### 4. Verify Connection

You should see output like:

```
17:30:45 connecting your-server.com 25565 as YourUsername (26.3 / proto 777 / view 32)
17:30:46 login ok, entering configuration
17:30:47 entering play state
17:30:48 spawned at 100.000 64.000 200.000
17:30:51 sent /login
17:30:56 afk action: jump
```

---

## ⚙️ Configuration

### Essential Settings

| Setting | Default | Description |
|---------|---------|-------------|
| `HOST` | `bagelsmp.com` | Server hostname or IP address |
| `PORT` | `25565` | Server port number |
| `NAME` | `""` | Bot's Minecraft username |
| `PASSWORD` | `""` | Server login password |
| `VERSION` | `26.3` | Minecraft protocol version |

### AFK Behavior

| Setting | Default | Description |
|---------|---------|-------------|
| `MIN_GAP` | `4.0` | Minimum seconds between AFK actions |
| `MAX_GAP` | `10.0` | Maximum seconds between AFK actions |
| `JUMP` | `True` | Enable random jumping (45% chance) |
| `VIEW_DISTANCE` | `32` | Client view distance in chunks |

### Connection Settings

| Setting | Default | Description |
|---------|---------|-------------|
| `RECONNECT` | `1` | Base reconnect delay (exponential backoff) |
| `LOGIN_DELAY` | `3.0` | Seconds to wait before sending `/login` |
| `USE_SRV` | `True` | Enable DNS SRV record lookup |
| `QUIET` | `False` | Suppress chat and AFK action logs |

### Example Configurations

<details>
<summary><b>Minimal Activity (Low Profile)</b></summary>

```python
MIN_GAP = 30.0
MAX_GAP = 60.0
JUMP = False
QUIET = True
VIEW_DISTANCE = 8
```
</details>

<details>
<summary><b>High Activity (Avoid Strict AFK Detection)</b></summary>

```python
MIN_GAP = 2.0
MAX_GAP = 5.0
JUMP = True
VIEW_DISTANCE = 32
```
</details>

<details>
<summary><b>Custom Server with SRV</b></summary>

```python
HOST = "play.example.com"
PORT = 25565
USE_SRV = True  # Will resolve _minecraft._tcp.play.example.com
```
</details>

For complete configuration documentation, see [docs/CONFIGURATION.md](docs/CONFIGURATION.md).

---

## 🎯 Supported Versions

| Minecraft Version | Protocol Number | Status |
|-------------------|-----------------|--------|
| 1.21.11 | 774 | ✅ Supported |
| 26.1 | 775 | ✅ Supported |
| 26.2 | 776 | ✅ Supported |
| 26.3 | 777 | ✅ Supported |

> **Note:** Packet IDs change between versions. The bot maintains separate lookup tables for each protocol version.

---

## 🔧 How It Works

### Connection Flow

```
┌─────────────┐     ┌─────────────┐     ┌─────────────┐     ┌─────────────┐
│  TCP Socket │ ──▶ │    Login    │ ──▶ │    Config   │ ──▶ │    Play     │
│   Connect   │     │    State    │     │    State    │     │    State    │
└─────────────┘     └─────────────┘     └─────────────┘     └─────────────┘
       │                   │                   │                   │
       ▼                   ▼                   ▼                   ▼
  Handshake           Offline UUID        Known Packs         Keep-Alive
  Protocol Ver        Compression         Registry Data       AFK Actions
  Server Addr         Login Success       Finish Config       Chunk ACK
```

### Protocol Implementation

The bot implements Minecraft Java Edition protocol directly:

1. **Handshake** — Sends protocol version, server address, and port
2. **Login** — Authenticates with offline-mode UUID (`MD5("OfflinePlayer:" + name)`)
3. **Compression** — Handles zlib compression if server requests it
4. **Configuration** — Processes known packs, cookies, and registry data
5. **Play** — Main loop with keep-alives, teleports, and AFK actions

### AFK Action System

```python
# Every MIN_GAP to MAX_GAP seconds:
if random.random() < 0.45 and JUMP:
    # 45% chance: Jump
    send(player_input, jump_pressed)
    sleep(0.12)
    send(player_input, jump_released)
else:
    # 55% chance: Look around
    yaw += random.uniform(-120, 120)
    pitch = random.uniform(-25, 25)
    send(look, yaw, pitch)
```

### Error Recovery

| Condition | Action |
|-----------|--------|
| No data for 40s (spawned) | Reconnect |
| No data for 60s (not spawned) | Reconnect |
| Dead for 12+ seconds | Reconnect |
| 6+ teleports in 1 second | Quiet mode 20s |
| 4 consecutive setback loops | Reconnect |
| Disconnect/kick | Exponential backoff reconnect |

For technical details, see [docs/PROTOCOL.md](docs/PROTOCOL.md).

---

## 📚 Documentation

| Document | Description |
|----------|-------------|
| [Configuration Guide](docs/CONFIGURATION.md) | Complete reference for all settings |
| [Protocol Implementation](docs/PROTOCOL.md) | Technical protocol details |
| [Troubleshooting](docs/TROUBLESHOOTING.md) | Common issues and solutions |
| [FAQ](docs/FAQ.md) | Frequently asked questions |
| [Contributing](CONTRIBUTING.md) | How to contribute |
| [Code of Conduct](CODE_OF_CONDUCT.md) | Community guidelines |
| [Security Policy](SECURITY.md) | Vulnerability reporting |
| [Changelog](CHANGELOG.md) | Version history |

---

## 📝 Logging

### Log File

Logs are written to `afk.log` in the script directory.

### Log Rotation

- **Max size:** 256 KB
- **Backups:** 1 file (`afk.log.1`)
- **Behavior:** Oldest logs are automatically deleted

### Log Format

```
HH:MM:SS message
```

### Example Output

```
17:30:45 connecting bagelsmp.com 25565 as AFKBot (26.3 / proto 777 / view 32)
17:30:45 SRV -> mc.bagelsmp.com 25565
17:30:46 login ok, entering configuration
17:30:47 entering play state
17:30:48 spawned at 100.000 64.000 200.000
17:30:51 sent /login
17:30:56 afk action: jump
17:31:02 [chat] [Server] Welcome to BagelSMP!
17:31:08 afk action: look
```

### Viewing Logs

```bash
# Linux/macOS
tail -f afk.log

# Windows PowerShell
Get-Content afk.log -Wait -Tail 20
```

---

## 🖥️ Running as a Service

### Linux (systemd)

Create `/etc/systemd/system/minecraft-afk.service`:

```ini
[Unit]
Description=Minecraft AFK Bot
After=network.target

[Service]
Type=simple
User=youruser
WorkingDirectory=/path/to/minecraft-afk-bot
ExecStart=/usr/bin/python3 bot.py
Restart=always
RestartSec=10

[Install]
WantedBy=multi-user.target
```

Enable and start:

```bash
sudo systemctl enable minecraft-afk
sudo systemctl start minecraft-afk
```

### Windows (Task Scheduler)

1. Open Task Scheduler
2. Create Basic Task → Name: "Minecraft AFK Bot"
3. Trigger: "When the computer starts"
4. Action: "Start a program"
   - Program: `python`
   - Arguments: `bot.py`
   - Start in: `C:\path\to\minecraft-afk-bot`
5. Check "Run whether user is logged on or not"

### Docker (Optional)

```dockerfile
FROM python:3.12-slim
WORKDIR /app
COPY bot.py .
CMD ["python", "bot.py"]
```

```bash
docker build -t minecraft-afk-bot .
docker run -d --name afk-bot --restart unless-stopped minecraft-afk-bot
```

---

## 🔍 Troubleshooting

### Common Issues

| Issue | Solution |
|-------|----------|
| "Server is online-mode" | Bot only supports offline-mode servers |
| "Connection refused" | Check hostname, port, and firewall |
| "Setback loop persists" | Increase `MIN_GAP`/`MAX_GAP` or disable `JUMP` |
| Bot doesn't login | Verify `PASSWORD` and increase `LOGIN_DELAY` |
| Kicked for inactivity | Decrease `MIN_GAP`/`MAX_GAP`, enable `JUMP` |

For detailed troubleshooting, see [docs/TROUBLESHOOTING.md](docs/TROUBLESHOOTING.md).

---

## ❓ FAQ

**Q: Does this work with Microsoft accounts?**
A: No, only offline-mode servers (`online-mode=false`).

**Q: Can I run multiple bots?**
A: Yes, use different usernames and run from separate directories.

**Q: How much bandwidth does it use?**
A: Minimal — typically a few KB/s. The bot skips most packet data.

**Q: Can it move around or interact?**
A: No, it only jumps in place and looks around. No walking, mining, or interaction.

**Q: Is this allowed on servers?**
A: Check your server's rules. Some prohibit bots or AFK accounts.

For more questions, see [docs/FAQ.md](docs/FAQ.md).

---

## 🤝 Contributing

Contributions are welcome! Please read [CONTRIBUTING.md](CONTRIBUTING.md) first.

### Quick Contribution Guide

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing`)
3. Commit changes (`git commit -m 'Add amazing feature'`)
4. Push to branch (`git push origin feature/amazing`)
5. Open a Pull Request

### Guidelines

- Maintain zero-dependency philosophy (stdlib only)
- Test on a local offline-mode server
- Follow existing code style
- Update documentation as needed

---

## 🔒 Security

### Reporting Vulnerabilities

Please use [GitHub Security Advisories](https://github.com/zyqelith/minecraft-afk-bot/security/advisories/new) for private reporting.

### Security Notes

- Passwords are stored in plain text in `bot.py`
- Never commit credentials to version control
- Only use on trusted offline-mode servers
- The bot does not support Microsoft authentication

See [SECURITY.md](SECURITY.md) for details.

---

## ⚠️ Disclaimer

This bot is designed for **offline-mode servers only**. It does not support Microsoft/Mojang authentication.

- Use responsibly and in accordance with server rules
- Some servers prohibit bots or AFK accounts
- The authors are not responsible for bans or other consequences
- This project is not affiliated with Mojang or Microsoft

---

## 📄 License

This project is licensed under the **MIT License** — see [LICENSE](LICENSE) for details.

```
MIT License

Copyright (c) 2026 zyqelith

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction...
```

---

<div align="center">

**Made with ❤️ by [zyqelith](https://github.com/zyqelith)**

⭐ Star this repo if you find it useful!

[Report Bug](https://github.com/zyqelith/minecraft-afk-bot/issues/new?template=bug_report.yml) • [Request Feature](https://github.com/zyqelith/minecraft-afk-bot/issues/new?template=feature_request.yml) • [Ask Question](https://github.com/zyqelith/minecraft-afk-bot/issues/new?template=question.yml)

</div>
