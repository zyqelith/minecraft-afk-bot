<div align="center">

<p>
  <img src="https://raw.githubusercontent.com/simple-icons/simple-icons/develop/icons/python.svg" width="64" height="64" alt="Python">
  <img src="https://raw.githubusercontent.com/simple-icons/simple-icons/develop/icons/minecraft.svg" width="64" height="64" alt="Minecraft">
</p>

# Minecraft AFK Bot

<p>
  <a href="https://github.com/zyqelith/minecraft-afk-bot/actions/workflows/python-check.yml"><img src="https://github.com/zyqelith/minecraft-afk-bot/actions/workflows/python-check.yml/badge.svg" alt="Python Check"></a>
  <a href="https://opensource.org/licenses/MIT"><img src="https://img.shields.io/badge/License-MIT-yellow.svg" alt="License: MIT"></a>
  <a href="https://www.python.org/downloads/"><img src="https://img.shields.io/badge/python-3.10+-blue.svg" alt="Python 3.10+"></a>
  <a href="https://github.com/zyqelith/minecraft-afk-bot"><img src="https://img.shields.io/badge/dependencies-zero-brightgreen.svg" alt="Zero Dependencies"></a>
</p>

<p>
  <a href="https://github.com/zyqelith/minecraft-afk-bot/stargazers"><img src="https://img.shields.io/github/stars/zyqelith/minecraft-afk-bot?style=social" alt="GitHub stars"></a>
  <a href="https://github.com/zyqelith/minecraft-afk-bot/issues"><img src="https://img.shields.io/github/issues/zyqelith/minecraft-afk-bot" alt="GitHub issues"></a>
  <a href="https://github.com/zyqelith/minecraft-afk-bot/commits/main"><img src="https://img.shields.io/github/last-commit/zyqelith/minecraft-afk-bot" alt="GitHub last commit"></a>
  <a href="https://github.com/zyqelith/minecraft-afk-bot/network/members"><img src="https://img.shields.io/github/forks/zyqelith/minecraft-afk-bot?style=social" alt="GitHub forks"></a>
</p>

**A lightweight, zero-dependency Python bot that keeps your Minecraft account online 24/7**

Built with raw socket programming — no external libraries, no pip install, just pure Python.

<p>
  <a href="#features"><img src="https://img.shields.io/badge/-Features-blue?style=flat-square" alt="Features"></a>
  <a href="#quick-start"><img src="https://img.shields.io/badge/-Quick%20Start-green?style=flat-square" alt="Quick Start"></a>
  <a href="#documentation"><img src="https://img.shields.io/badge/-Documentation-orange?style=flat-square" alt="Documentation"></a>
  <a href="#configuration"><img src="https://img.shields.io/badge/-Configuration-red?style=flat-square" alt="Configuration"></a>
  <a href="docs/FAQ.md"><img src="https://img.shields.io/badge/-FAQ-purple?style=flat-square" alt="FAQ"></a>
  <a href="CONTRIBUTING.md"><img src="https://img.shields.io/badge/-Contributing-pink?style=flat-square" alt="Contributing"></a>
</p>

</div>

---

## Table of Contents

- [Overview](#overview)
- [Features](#features)
- [Requirements](#requirements)
- [Quick Start](#quick-start)
- [Configuration](#configuration)
- [Supported Versions](#supported-versions)
- [How It Works](#how-it-works)
- [Documentation](#documentation)
- [Logging](#logging)
- [Running as a Service](#running-as-a-service)
- [Troubleshooting](#troubleshooting)
- [FAQ](#faq)
- [Contributing](#contributing)
- [Security](#security)
- [Disclaimer](#disclaimer)
- [License](#license)

---

## Overview

<p align="center">
  <img src="https://img.shields.io/badge/Lightweight-Single%20File-blue?style=for-the-badge" alt="Lightweight">
  <img src="https://img.shields.io/badge/Zero-Dependencies-brightgreen?style=for-the-badge" alt="Zero Dependencies">
  <img src="https://img.shields.io/badge/Self--Healing-Auto%20Reconnect-orange?style=for-the-badge" alt="Self-Healing">
  <img src="https://img.shields.io/badge/Smart-Adaptive%20ACK-purple?style=for-the-badge" alt="Smart">
</p>

Minecraft AFK Bot is a minimalist solution for keeping your account online on offline-mode Minecraft servers. Whether you need to keep a chunk loaded, maintain your position on a server, or simply stay connected, this bot handles it automatically.

<table>
<tr>
<td width="25%" align="center">
  <img src="https://img.shields.io/badge/-Lightweight-blue?style=flat-square" alt="Lightweight"><br>
  <b>Lightweight</b><br>
  Single file, ~800 lines, no bloat
</td>
<td width="25%" align="center">
  <img src="https://img.shields.io/badge/-Zero%20Deps-brightgreen?style=flat-square" alt="Zero Dependencies"><br>
  <b>Zero Dependencies</b><br>
  Uses only Python standard library
</td>
<td width="25%" align="center">
  <img src="https://img.shields.io/badge/-Self%20Healing-orange?style=flat-square" alt="Self-Healing"><br>
  <b>Self-Healing</b><br>
  Auto-reconnects, auto-respawns
</td>
<td width="25%" align="center">
  <img src="https://img.shields.io/badge/-Smart-purple?style=flat-square" alt="Smart"><br>
  <b>Smart</b><br>
  Adaptive chunk acknowledgment
</td>
</tr>
</table>

---

## Features

### Core Features

<p>
  <img src="https://img.shields.io/badge/Zero%20Dependencies-Pure%20Python-brightgreen?style=flat-square" alt="Zero Dependencies">
  <img src="https://img.shields.io/badge/Multi--Version-4%20Protocols-blue?style=flat-square" alt="Multi-Version">
  <img src="https://img.shields.io/badge/Auto--Reconnect-Exponential%20Backoff-orange?style=flat-square" alt="Auto-Reconnect">
  <img src="https://img.shields.io/badge/AFK%20Actions-Jump%20%26%20Look-yellow?style=flat-square" alt="AFK Actions">
  <img src="https://img.shields.io/badge/Auto--Login-%2Flogin%20Command-red?style=flat-square" alt="Auto-Login">
  <img src="https://img.shields.io/badge/Auto--Respawn-Death%20Detection-purple?style=flat-square" alt="Auto-Respawn">
</p>

| Feature | Description |
|---------|-------------|
| <img src="https://img.shields.io/badge/-Zero%20Dependencies-brightgreen?style=flat-square" alt=""> | Pure Python 3 standard library — no `pip install` needed |
| <img src="https://img.shields.io/badge/-Multi--Version-blue?style=flat-square" alt=""> | Supports 1.21.11, 26.1, 26.2, 26.3 protocols |
| <img src="https://img.shields.io/badge/-Auto--Reconnect-orange?style=flat-square" alt=""> | Exponential backoff with configurable base delay |
| <img src="https://img.shields.io/badge/-AFK%20Actions-yellow?style=flat-square" alt=""> | Random jumping and looking around to prevent kicks |
| <img src="https://img.shields.io/badge/-Auto--Login-red?style=flat-square" alt=""> | Automatically sends `/login` command after spawning |
| <img src="https://img.shields.io/badge/-Auto--Respawn-purple?style=flat-square" alt=""> | Detects death and respawns automatically |

### Advanced Features

<p>
  <img src="https://img.shields.io/badge/Setback%20Detection-Loop%20Recovery-critical?style=flat-square" alt="Setback Detection">
  <img src="https://img.shields.io/badge/SRV%20Lookup-DNS%20Resolution-informational?style=flat-square" alt="SRV Lookup">
  <img src="https://img.shields.io/badge/Adaptive%20ACK-Network%20Aware-success?style=flat-square" alt="Adaptive ACK">
  <img src="https://img.shields.io/badge/Log%20Rotation-256%20KB-blueviolet?style=flat-square" alt="Log Rotation">
  <img src="https://img.shields.io/badge/Quiet%20Mode-Minimal%20Logs-lightgrey?style=flat-square" alt="Quiet Mode">
  <img src="https://img.shields.io/badge/Timeout%20Detection-40--60s-ff69b4?style=flat-square" alt="Timeout Detection">
</p>

| Feature | Description |
|---------|-------------|
| <img src="https://img.shields.io/badge/-Setback%20Detection-critical?style=flat-square" alt=""> | Detects teleport loops and reconnects after 4 attempts |
| <img src="https://img.shields.io/badge/-SRV%20Lookup-informational?style=flat-square" alt=""> | Automatically resolves `_minecraft._tcp` DNS records |
| <img src="https://img.shields.io/badge/-Adaptive%20ACK-success?style=flat-square" alt=""> | Adjusts chunk acknowledgment rate based on network conditions |
| <img src="https://img.shields.io/badge/-Log%20Rotation-blueviolet?style=flat-square" alt=""> | Automatic log file rotation at 256 KB |
| <img src="https://img.shields.io/badge/-Quiet%20Mode-lightgrey?style=flat-square" alt=""> | Suppress chat messages and AFK action logs |
| <img src="https://img.shields.io/badge/-Timeout%20Detection-ff69b4?style=flat-square" alt=""> | Reconnects if no data received for 40-60 seconds |

### Capabilities

<table>
<tr>
<th width="50%">
  <img src="https://img.shields.io/badge/-What%20It%20Does-brightgreen?style=for-the-badge" alt="What It Does">
</th>
<th width="50%">
  <img src="https://img.shields.io/badge/-What%20It%20Doesn't%20Do-red?style=for-the-badge" alt="What It Doesn't Do">
</th>
</tr>
<tr>
<td>

- <img src="https://img.shields.io/badge/-Connect-brightgreen?style=flat-square" alt=""> Connects to offline-mode servers
- <img src="https://img.shields.io/badge/-Keep--Alive-brightgreen?style=flat-square" alt=""> Maintains connection with keep-alives
- <img src="https://img.shields.io/badge/-AFK%20Actions-brightgreen?style=flat-square" alt=""> Performs random AFK actions
- <img src="https://img.shields.io/badge/-Teleports-brightgreen?style=flat-square" alt=""> Confirms teleports and handles setbacks
- <img src="https://img.shields.io/badge/-Chunk%20ACK-brightgreen?style=flat-square" alt=""> Acknowledges chunk batches adaptively
- <img src="https://img.shields.io/badge/-Pings-brightgreen?style=flat-square" alt=""> Responds to pings and cookies
- <img src="https://img.shields.io/badge/-Resource%20Packs-brightgreen?style=flat-square" alt=""> Handles resource pack requests
- <img src="https://img.shields.io/badge/-Chat%20Logs-brightgreen?style=flat-square" alt=""> Logs chat messages (optional)

</td>
<td>

- <img src="https://img.shields.io/badge/-Microsoft%20Auth-red?style=flat-square" alt=""> Microsoft/Mojang authentication
- <img src="https://img.shields.io/badge/-Movement-red?style=flat-square" alt=""> Walking, mining, or building
- <img src="https://img.shields.io/badge/-Chat%20Commands-red?style=flat-square" alt=""> Chat commands or responses
- <img src="https://img.shields.io/badge/-Inventory-red?style=flat-square" alt=""> Inventory management
- <img src="https://img.shields.io/badge/-Entities-red?style=flat-square" alt=""> Entity interaction

</td>
</tr>
</table>

---

## Requirements

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.10%2B-blue?style=for-the-badge&logo=python&logoColor=white" alt="Python 3.10+">
  <img src="https://img.shields.io/badge/Server-Offline%20Mode-green?style=for-the-badge" alt="Offline Mode">
  <img src="https://img.shields.io/badge/OS-Cross%20Platform-lightgrey?style=for-the-badge" alt="Cross Platform">
  <img src="https://img.shields.io/badge/Network-TCP%20Access-orange?style=for-the-badge" alt="TCP Access">
</p>

| Requirement | Details |
|-------------|---------|
| <img src="https://img.shields.io/badge/-Python-blue?style=flat-square&logo=python&logoColor=white" alt="Python"> | 3.10 or higher (tested on 3.10, 3.11, 3.12, 3.13) |
| <img src="https://img.shields.io/badge/-Server-green?style=flat-square" alt="Server"> | Offline-mode Minecraft server (`online-mode=false`) |
| <img src="https://img.shields.io/badge/-OS-lightgrey?style=flat-square" alt="OS"> | Windows, Linux, macOS — anywhere Python runs |
| <img src="https://img.shields.io/badge/-Network-orange?style=flat-square" alt="Network"> | Outbound TCP access to server port |

---

## Quick Start

<p align="center">
  <img src="https://img.shields.io/badge/Step%201-Clone-blue?style=for-the-badge" alt="Step 1">
  <img src="https://img.shields.io/badge/Step%202-Configure-green?style=for-the-badge" alt="Step 2">
  <img src="https://img.shields.io/badge/Step%203-Run-orange?style=for-the-badge" alt="Step 3">
  <img src="https://img.shields.io/badge/Step%204-Verify-purple?style=for-the-badge" alt="Step 4">
</p>

### <img src="https://img.shields.io/badge/1-Clone-blue?style=flat-square" alt="1"> Clone the Repository

```bash
git clone https://github.com/zyqelith/minecraft-afk-bot.git
cd minecraft-afk-bot
```

### <img src="https://img.shields.io/badge/2-Configure-green?style=flat-square" alt="2"> Configure the Bot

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

### <img src="https://img.shields.io/badge/3-Run-orange?style=flat-square" alt="3"> Run the Bot

```bash
python bot.py
```

### <img src="https://img.shields.io/badge/4-Verify-purple?style=flat-square" alt="4"> Verify Connection

You should see output like:

```text
17:30:45 connecting your-server.com 25565 as YourUsername (26.3 / proto 777 / view 32)
17:30:46 login ok, entering configuration
17:30:47 entering play state
17:30:48 spawned at 100.000 64.000 200.000
17:30:51 sent /login
17:30:56 afk action: jump
```

---

## Configuration

### Essential Settings

<p>
  <img src="https://img.shields.io/badge/HOST-Server%20Address-blue?style=flat-square" alt="HOST">
  <img src="https://img.shields.io/badge/PORT-25565-green?style=flat-square" alt="PORT">
  <img src="https://img.shields.io/badge/NAME-Username-orange?style=flat-square" alt="NAME">
  <img src="https://img.shields.io/badge/PASSWORD-Secret-red?style=flat-square" alt="PASSWORD">
  <img src="https://img.shields.io/badge/VERSION-26.3-purple?style=flat-square" alt="VERSION">
</p>

| Setting | Default | Description |
|---------|---------|-------------|
| <img src="https://img.shields.io/badge/-HOST-blue?style=flat-square" alt=""> | `bagelsmp.com` | Server hostname or IP address |
| <img src="https://img.shields.io/badge/-PORT-green?style=flat-square" alt=""> | `25565` | Server port number |
| <img src="https://img.shields.io/badge/-NAME-orange?style=flat-square" alt=""> | `""` | Bot's Minecraft username |
| <img src="https://img.shields.io/badge/-PASSWORD-red?style=flat-square" alt=""> | `""` | Server login password |
| <img src="https://img.shields.io/badge/-VERSION-purple?style=flat-square" alt=""> | `26.3` | Minecraft protocol version |

### AFK Behavior

<p>
  <img src="https://img.shields.io/badge/MIN__GAP-4.0s-yellow?style=flat-square" alt="MIN_GAP">
  <img src="https://img.shields.io/badge/MAX__GAP-10.0s-yellow?style=flat-square" alt="MAX_GAP">
  <img src="https://img.shields.io/badge/JUMP-Enabled-brightgreen?style=flat-square" alt="JUMP">
  <img src="https://img.shields.io/badge/VIEW__DISTANCE-32-blue?style=flat-square" alt="VIEW_DISTANCE">
</p>

| Setting | Default | Description |
|---------|---------|-------------|
| <img src="https://img.shields.io/badge/-MIN__GAP-yellow?style=flat-square" alt=""> | `4.0` | Minimum seconds between AFK actions |
| <img src="https://img.shields.io/badge/-MAX__GAP-yellow?style=flat-square" alt=""> | `10.0` | Maximum seconds between AFK actions |
| <img src="https://img.shields.io/badge/-JUMP-brightgreen?style=flat-square" alt=""> | `True` | Enable random jumping (45% chance) |
| <img src="https://img.shields.io/badge/-VIEW__DISTANCE-blue?style=flat-square" alt=""> | `32` | Client view distance in chunks |

### Connection Settings

<p>
  <img src="https://img.shields.io/badge/RECONNECT-1s-critical?style=flat-square" alt="RECONNECT">
  <img src="https://img.shields.io/badge/LOGIN__DELAY-3.0s-informational?style=flat-square" alt="LOGIN_DELAY">
  <img src="https://img.shields.io/badge/USE__SRV-Enabled-success?style=flat-square" alt="USE_SRV">
  <img src="https://img.shields.io/badge/QUIET-Disabled-lightgrey?style=flat-square" alt="QUIET">
</p>

| Setting | Default | Description |
|---------|---------|-------------|
| <img src="https://img.shields.io/badge/-RECONNECT-critical?style=flat-square" alt=""> | `1` | Base reconnect delay (exponential backoff) |
| <img src="https://img.shields.io/badge/-LOGIN__DELAY-informational?style=flat-square" alt=""> | `3.0` | Seconds to wait before sending `/login` |
| <img src="https://img.shields.io/badge/-USE__SRV-success?style=flat-square" alt=""> | `True` | Enable DNS SRV record lookup |
| <img src="https://img.shields.io/badge/-QUIET-lightgrey?style=flat-square" alt=""> | `False` | Suppress chat and AFK action logs |

### Example Configurations

<details>
<summary><img src="https://img.shields.io/badge/-Minimal%20Activity-lightgrey?style=flat-square" alt=""> <b>Minimal Activity (Low Profile)</b></summary>

```python
MIN_GAP = 30.0
MAX_GAP = 60.0
JUMP = False
QUIET = True
VIEW_DISTANCE = 8
```
</details>

<details>
<summary><img src="https://img.shields.io/badge/-High%20Activity-orange?style=flat-square" alt=""> <b>High Activity (Avoid Strict AFK Detection)</b></summary>

```python
MIN_GAP = 2.0
MAX_GAP = 5.0
JUMP = True
VIEW_DISTANCE = 32
```
</details>

<details>
<summary><img src="https://img.shields.io/badge/-Custom%20SRV-blue?style=flat-square" alt=""> <b>Custom Server with SRV</b></summary>

```python
HOST = "play.example.com"
PORT = 25565
USE_SRV = True  # Will resolve _minecraft._tcp.play.example.com
```
</details>

For complete configuration documentation, see [docs/CONFIGURATION.md](docs/CONFIGURATION.md).

---

## Supported Versions

<p align="center">
  <img src="https://img.shields.io/badge/1.21.11-Protocol%20774-blue?style=for-the-badge" alt="1.21.11">
  <img src="https://img.shields.io/badge/26.1-Protocol%20775-green?style=for-the-badge" alt="26.1">
  <img src="https://img.shields.io/badge/26.2-Protocol%20776-orange?style=for-the-badge" alt="26.2">
  <img src="https://img.shields.io/badge/26.3-Protocol%20777-purple?style=for-the-badge" alt="26.3">
</p>

| Minecraft Version | Protocol Number | Status |
|-------------------|-----------------|--------|
| <img src="https://img.shields.io/badge/-1.21.11-blue?style=flat-square" alt=""> | 774 | <img src="https://img.shields.io/badge/-Supported-brightgreen?style=flat-square" alt="Supported"> |
| <img src="https://img.shields.io/badge/-26.1-green?style=flat-square" alt=""> | 775 | <img src="https://img.shields.io/badge/-Supported-brightgreen?style=flat-square" alt="Supported"> |
| <img src="https://img.shields.io/badge/-26.2-orange?style=flat-square" alt=""> | 776 | <img src="https://img.shields.io/badge/-Supported-brightgreen?style=flat-square" alt="Supported"> |
| <img src="https://img.shields.io/badge/-26.3-purple?style=flat-square" alt=""> | 777 | <img src="https://img.shields.io/badge/-Supported-brightgreen?style=flat-square" alt="Supported"> |

> **Note:** Packet IDs change between versions. The bot maintains separate lookup tables for each protocol version.

---

## How It Works

### Connection Flow

<p align="center">
  <img src="https://img.shields.io/badge/TCP-Socket-blue?style=for-the-badge" alt="TCP">
  <img src="https://img.shields.io/badge/%E2%86%92-lightgrey?style=for-the-badge" alt="→">
  <img src="https://img.shields.io/badge/Login-State-green?style=for-the-badge" alt="Login">
  <img src="https://img.shields.io/badge/%E2%86%92-lightgrey?style=for-the-badge" alt="→">
  <img src="https://img.shields.io/badge/Config-State-orange?style=for-the-badge" alt="Config">
  <img src="https://img.shields.io/badge/%E2%86%92-lightgrey?style=for-the-badge" alt="→">
  <img src="https://img.shields.io/badge/Play-State-purple?style=for-the-badge" alt="Play">
</p>

```mermaid
flowchart LR
    A[TCP Socket] --> B[Login State]
    B --> C[Config State]
    C --> D[Play State]

    A --> A1[Handshake]
    B --> B1[Offline UUID]
    C --> C1[Known Packs]
    D --> D1[Keep-Alive]

    A1 --> A2[Protocol Version]
    B1 --> B2[Compression]
    C1 --> C2[Registry Data]
    D1 --> D2[AFK Actions]
```

### Protocol Implementation

<p>
  <img src="https://img.shields.io/badge/1-Handshake-blue?style=flat-square" alt="1">
  <img src="https://img.shields.io/badge/2-Login-green?style=flat-square" alt="2">
  <img src="https://img.shields.io/badge/3-Compression-orange?style=flat-square" alt="3">
  <img src="https://img.shields.io/badge/4-Configuration-red?style=flat-square" alt="4">
  <img src="https://img.shields.io/badge/5-Play-purple?style=flat-square" alt="5">
</p>

The bot implements Minecraft Java Edition protocol directly:

1. <img src="https://img.shields.io/badge/-Handshake-blue?style=flat-square" alt=""> **Handshake** — Sends protocol version, server address, and port
2. <img src="https://img.shields.io/badge/-Login-green?style=flat-square" alt=""> **Login** — Authenticates with offline-mode UUID (`MD5("OfflinePlayer:" + name)`)
3. <img src="https://img.shields.io/badge/-Compression-orange?style=flat-square" alt=""> **Compression** — Handles zlib compression if server requests it
4. <img src="https://img.shields.io/badge/-Configuration-red?style=flat-square" alt=""> **Configuration** — Processes known packs, cookies, and registry data
5. <img src="https://img.shields.io/badge/-Play-purple?style=flat-square" alt=""> **Play** — Main loop with keep-alives, teleports, and AFK actions

### AFK Action System

<p>
  <img src="https://img.shields.io/badge/45%25-Jump-yellow?style=flat-square" alt="45% Jump">
  <img src="https://img.shields.io/badge/55%25-Look-blue?style=flat-square" alt="55% Look">
</p>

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

<p>
  <img src="https://img.shields.io/badge/Timeout-40--60s-critical?style=flat-square" alt="Timeout">
  <img src="https://img.shields.io/badge/Death-12s%20Stuck-red?style=flat-square" alt="Death">
  <img src="https://img.shields.io/badge/Setback-6%2B%20Teleports-orange?style=flat-square" alt="Setback">
  <img src="https://img.shields.io/badge/Loops-4%20Attempts-yellow?style=flat-square" alt="Loops">
</p>

| Condition | Action |
|-----------|--------|
| <img src="https://img.shields.io/badge/-No%20Data%2040s-critical?style=flat-square" alt=""> | Reconnect (spawned) |
| <img src="https://img.shields.io/badge/-No%20Data%2060s-critical?style=flat-square" alt=""> | Reconnect (not spawned) |
| <img src="https://img.shields.io/badge/-Dead%2012s-red?style=flat-square" alt=""> | Reconnect |
| <img src="https://img.shields.io/badge/-6%2B%20Teleports-orange?style=flat-square" alt=""> | Quiet mode 20s |
| <img src="https://img.shields.io/badge/-4%20Setback%20Loops-yellow?style=flat-square" alt=""> | Reconnect |
| <img src="https://img.shields.io/badge/-Disconnect-blue?style=flat-square" alt=""> | Exponential backoff reconnect |

For technical details, see [docs/PROTOCOL.md](docs/PROTOCOL.md).

---

## Documentation

<p align="center">
  <a href="docs/CONFIGURATION.md"><img src="https://img.shields.io/badge/Configuration-Guide-blue?style=for-the-badge" alt="Configuration"></a>
  <a href="docs/PROTOCOL.md"><img src="https://img.shields.io/badge/Protocol-Implementation-green?style=for-the-badge" alt="Protocol"></a>
  <a href="docs/TROUBLESHOOTING.md"><img src="https://img.shields.io/badge/Troubleshooting-Guide-orange?style=for-the-badge" alt="Troubleshooting"></a>
  <a href="docs/FAQ.md"><img src="https://img.shields.io/badge/FAQ-Questions-purple?style=for-the-badge" alt="FAQ"></a>
</p>

| Document | Description |
|----------|-------------|
| <a href="docs/CONFIGURATION.md"><img src="https://img.shields.io/badge/-Configuration-blue?style=flat-square" alt=""></a> | Complete reference for all settings |
| <a href="docs/PROTOCOL.md"><img src="https://img.shields.io/badge/-Protocol-green?style=flat-square" alt=""></a> | Technical protocol details |
| <a href="docs/TROUBLESHOOTING.md"><img src="https://img.shields.io/badge/-Troubleshooting-orange?style=flat-square" alt=""></a> | Common issues and solutions |
| <a href="docs/FAQ.md"><img src="https://img.shields.io/badge/-FAQ-purple?style=flat-square" alt=""></a> | Frequently asked questions |
| <a href="CONTRIBUTING.md"><img src="https://img.shields.io/badge/-Contributing-pink?style=flat-square" alt=""></a> | How to contribute |
| <a href="CODE_OF_CONDUCT.md"><img src="https://img.shields.io/badge/-Code%20of%20Conduct-lightgrey?style=flat-square" alt=""></a> | Community guidelines |
| <a href="SECURITY.md"><img src="https://img.shields.io/badge/-Security-critical?style=flat-square" alt=""></a> | Vulnerability reporting |
| <a href="CHANGELOG.md"><img src="https://img.shields.io/badge/-Changelog-informational?style=flat-square" alt=""></a> | Version history |

---

## Logging

<p>
  <img src="https://img.shields.io/badge/Log%20File-afk.log-blue?style=flat-square" alt="Log File">
  <img src="https://img.shields.io/badge/Max%20Size-256%20KB-green?style=flat-square" alt="Max Size">
  <img src="https://img.shields.io/badge/Backups-1%20File-orange?style=flat-square" alt="Backups">
  <img src="https://img.shields.io/badge/Format-HH%3AMM%3ASS-purple?style=flat-square" alt="Format">
</p>

### Log File

Logs are written to `afk.log` in the script directory.

### Log Rotation

- <img src="https://img.shields.io/badge/-Max%20Size-blue?style=flat-square" alt=""> **Max size:** 256 KB
- <img src="https://img.shields.io/badge/-Backups-green?style=flat-square" alt=""> **Backups:** 1 file (`afk.log.1`)
- <img src="https://img.shields.io/badge/-Behavior-orange?style=flat-square" alt=""> **Behavior:** Oldest logs are automatically deleted

### Log Format

```text
HH:MM:SS message
```

### Example Output

```text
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

<p>
  <img src="https://img.shields.io/badge/Linux-tail%20--f-yellow?style=flat-square&logo=linux&logoColor=white" alt="Linux">
  <img src="https://img.shields.io/badge/macOS-tail%20--f-lightgrey?style=flat-square&logo=apple&logoColor=white" alt="macOS">
  <img src="https://img.shields.io/badge/Windows-Get--Content-blue?style=flat-square&logo=windows&logoColor=white" alt="Windows">
</p>

```bash
# Linux/macOS
tail -f afk.log

# Windows PowerShell
Get-Content afk.log -Wait -Tail 20
```

---

## Running as a Service

<p align="center">
  <img src="https://img.shields.io/badge/Linux-systemd-yellow?style=for-the-badge&logo=linux&logoColor=white" alt="Linux">
  <img src="https://img.shields.io/badge/Windows-Task%20Scheduler-blue?style=for-the-badge&logo=windows&logoColor=white" alt="Windows">
  <img src="https://img.shields.io/badge/Docker-Container-informational?style=for-the-badge&logo=docker&logoColor=white" alt="Docker">
</p>

### <img src="https://img.shields.io/badge/-Linux-yellow?style=flat-square&logo=linux&logoColor=white" alt="Linux"> Linux (systemd)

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

### <img src="https://img.shields.io/badge/-Windows-blue?style=flat-square&logo=windows&logoColor=white" alt="Windows"> Windows (Task Scheduler)

1. Open Task Scheduler
2. Create Basic Task → Name: "Minecraft AFK Bot"
3. Trigger: "When the computer starts"
4. Action: "Start a program"
   - Program: `python`
   - Arguments: `bot.py`
   - Start in: `C:\path\to\minecraft-afk-bot`
5. Check "Run whether user is logged on or not"

### <img src="https://img.shields.io/badge/-Docker-informational?style=flat-square&logo=docker&logoColor=white" alt="Docker"> Docker (Optional)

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

## Troubleshooting

<p>
  <img src="https://img.shields.io/badge/Online%20Mode-Not%20Supported-critical?style=flat-square" alt="Online Mode">
  <img src="https://img.shields.io/badge/Connection-Refused-red?style=flat-square" alt="Connection">
  <img src="https://img.shields.io/badge/Setback-Loop-orange?style=flat-square" alt="Setback">
  <img src="https://img.shields.io/badge/Login-Issues-yellow?style=flat-square" alt="Login">
  <img src="https://img.shields.io/badge/AFK-Kicks-blue?style=flat-square" alt="AFK">
</p>

### Common Issues

| Issue | Solution |
|-------|----------|
| <img src="https://img.shields.io/badge/-Online%20Mode-critical?style=flat-square" alt=""> "Server is online-mode" | Bot only supports offline-mode servers |
| <img src="https://img.shields.io/badge/-Connection%20Refused-red?style=flat-square" alt=""> "Connection refused" | Check hostname, port, and firewall |
| <img src="https://img.shields.io/badge/-Setback%20Loop-orange?style=flat-square" alt=""> "Setback loop persists" | Increase `MIN_GAP`/`MAX_GAP` or disable `JUMP` |
| <img src="https://img.shields.io/badge/-Login%20Failed-yellow?style=flat-square" alt=""> Bot doesn't login | Verify `PASSWORD` and increase `LOGIN_DELAY` |
| <img src="https://img.shields.io/badge/-AFK%20Kick-blue?style=flat-square" alt=""> Kicked for inactivity | Decrease `MIN_GAP`/`MAX_GAP`, enable `JUMP` |

For detailed troubleshooting, see [docs/TROUBLESHOOTING.md](docs/TROUBLESHOOTING.md).

---

## FAQ

<p>
  <img src="https://img.shields.io/badge/Microsoft%20Accounts-Not%20Supported-critical?style=flat-square" alt="Microsoft">
  <img src="https://img.shields.io/badge/Multiple%20Bots-Supported-brightgreen?style=flat-square" alt="Multiple Bots">
  <img src="https://img.shields.io/badge/Bandwidth-Minimal-blue?style=flat-square" alt="Bandwidth">
  <img src="https://img.shields.io/badge/Movement-Not%20Supported-red?style=flat-square" alt="Movement">
  <img src="https://img.shields.io/badge/Server%20Rules-Check%20First-orange?style=flat-square" alt="Server Rules">
</p>

**<img src="https://img.shields.io/badge/-Q-blue?style=flat-square" alt="Q"> Does this work with Microsoft accounts?**
A: No, only offline-mode servers (`online-mode=false`).

**<img src="https://img.shields.io/badge/-Q-blue?style=flat-square" alt="Q"> Can I run multiple bots?**
A: Yes, use different usernames and run from separate directories.

**<img src="https://img.shields.io/badge/-Q-blue?style=flat-square" alt="Q"> How much bandwidth does it use?**
A: Minimal — typically a few KB/s. The bot skips most packet data.

**<img src="https://img.shields.io/badge/-Q-blue?style=flat-square" alt="Q"> Can it move around or interact?**
A: No, it only jumps in place and looks around. No walking, mining, or interaction.

**<img src="https://img.shields.io/badge/-Q-blue?style=flat-square" alt="Q"> Is this allowed on servers?**
A: Check your server's rules. Some prohibit bots or AFK accounts.

For more questions, see [docs/FAQ.md](docs/FAQ.md).

---

## Contributing

<p align="center">
  <img src="https://img.shields.io/badge/Contributions-Welcome-brightgreen?style=for-the-badge" alt="Contributions Welcome">
  <img src="https://img.shields.io/badge/PRs-Accepted-blue?style=for-the-badge" alt="PRs Accepted">
  <img src="https://img.shields.io/badge/Zero%20Deps-Required-orange?style=for-the-badge" alt="Zero Deps Required">
</p>

Contributions are welcome! Please read [CONTRIBUTING.md](CONTRIBUTING.md) first.

### Quick Contribution Guide

<p>
  <img src="https://img.shields.io/badge/1-Fork-blue?style=flat-square" alt="1">
  <img src="https://img.shields.io/badge/2-Branch-green?style=flat-square" alt="2">
  <img src="https://img.shields.io/badge/3-Commit-orange?style=flat-square" alt="3">
  <img src="https://img.shields.io/badge/4-Push-red?style=flat-square" alt="4">
  <img src="https://img.shields.io/badge/5-PR-purple?style=flat-square" alt="5">
</p>

1. <img src="https://img.shields.io/badge/-Fork-blue?style=flat-square" alt=""> Fork the repository
2. <img src="https://img.shields.io/badge/-Branch-green?style=flat-square" alt=""> Create a feature branch (`git checkout -b feature/amazing`)
3. <img src="https://img.shields.io/badge/-Commit-orange?style=flat-square" alt=""> Commit changes (`git commit -m 'Add amazing feature'`)
4. <img src="https://img.shields.io/badge/-Push-red?style=flat-square" alt=""> Push to branch (`git push origin feature/amazing`)
5. <img src="https://img.shields.io/badge/-PR-purple?style=flat-square" alt=""> Open a Pull Request

### Guidelines

- <img src="https://img.shields.io/badge/-Zero%20Deps-brightgreen?style=flat-square" alt=""> Maintain zero-dependency philosophy (stdlib only)
- <img src="https://img.shields.io/badge/-Test-blue?style=flat-square" alt=""> Test on a local offline-mode server
- <img src="https://img.shields.io/badge/-Style-orange?style=flat-square" alt=""> Follow existing code style
- <img src="https://img.shields.io/badge/-Docs-purple?style=flat-square" alt=""> Update documentation as needed

---

## Security

<p>
  <img src="https://img.shields.io/badge/Security-Policy-critical?style=for-the-badge" alt="Security Policy">
  <img src="https://img.shields.io/badge/Vulnerabilities-Private%20Reporting-red?style=for-the-badge" alt="Private Reporting">
</p>

### Reporting Vulnerabilities

Please use [GitHub Security Advisories](https://github.com/zyqelith/minecraft-afk-bot/security/advisories/new) for private reporting.

### Security Notes

- <img src="https://img.shields.io/badge/-Passwords-critical?style=flat-square" alt=""> Passwords are stored in plain text in `bot.py`
- <img src="https://img.shields.io/badge/-Credentials-red?style=flat-square" alt=""> Never commit credentials to version control
- <img src="https://img.shields.io/badge/-Trusted%20Servers-orange?style=flat-square" alt=""> Only use on trusted offline-mode servers
- <img src="https://img.shields.io/badge/-No%20Microsoft%20Auth-blue?style=flat-square" alt=""> The bot does not support Microsoft authentication

See [SECURITY.md](SECURITY.md) for details.

---

## Disclaimer

<p align="center">
  <img src="https://img.shields.io/badge/Offline%20Mode-Only-yellow?style=for-the-badge" alt="Offline Mode Only">
  <img src="https://img.shields.io/badge/Use%20Responsibly-Warning-orange?style=for-the-badge" alt="Use Responsibly">
  <img src="https://img.shields.io/badge/Not%20Affiliated-Mojang%2FMicrosoft-lightgrey?style=for-the-badge" alt="Not Affiliated">
</p>

This bot is designed for **offline-mode servers only**. It does not support Microsoft/Mojang authentication.

- <img src="https://img.shields.io/badge/-Server%20Rules-orange?style=flat-square" alt=""> Use responsibly and in accordance with server rules
- <img src="https://img.shields.io/badge/-Bot%20Bans-red?style=flat-square" alt=""> Some servers prohibit bots or AFK accounts
- <img src="https://img.shields.io/badge/-No%20Liability-lightgrey?style=flat-square" alt=""> The authors are not responsible for bans or other consequences
- <img src="https://img.shields.io/badge/-Not%20Affiliated-blue?style=flat-square" alt=""> This project is not affiliated with Mojang or Microsoft

---

## License

<p align="center">
  <img src="https://img.shields.io/badge/License-MIT-yellow?style=for-the-badge" alt="MIT License">
</p>

This project is licensed under the **MIT License** — see [LICENSE](LICENSE) for details.

---

<div align="center">

<p>
  <img src="https://img.shields.io/badge/Made%20by-zyqelith-blue?style=for-the-badge" alt="Made by zyqelith">
</p>

<p>
  <a href="https://github.com/zyqelith/minecraft-afk-bot/stargazers"><img src="https://img.shields.io/badge/Star-This%20Repo-yellow?style=for-the-badge&logo=github" alt="Star This Repo"></a>
</p>

<p>
  <a href="https://github.com/zyqelith/minecraft-afk-bot/issues/new?template=bug_report.yml"><img src="https://img.shields.io/badge/Report-Bug-critical?style=flat-square" alt="Report Bug"></a>
  <a href="https://github.com/zyqelith/minecraft-afk-bot/issues/new?template=feature_request.yml"><img src="https://img.shields.io/badge/Request-Feature-success?style=flat-square" alt="Request Feature"></a>
  <a href="https://github.com/zyqelith/minecraft-afk-bot/issues/new?template=question.yml"><img src="https://img.shields.io/badge/Ask-Question-informational?style=flat-square" alt="Ask Question"></a>
</p>

</div>
