# Frequently Asked Questions

## General

### What is this bot?

A lightweight Python script that keeps your Minecraft account online on offline-mode servers. It performs random actions (jumping, looking around) to avoid AFK kicks.

### Does it work with Microsoft/Mojang accounts?

No. This bot only supports offline-mode servers (`online-mode=false`). It does not implement Microsoft authentication.

### Is it allowed on servers?

Check your server's rules. Some servers prohibit bots or AFK accounts. Use responsibly.

### Does it need any dependencies?

No! Pure Python 3 standard library. Just `python bot.py` and you're running.

## Technical

### What Python version do I need?

Python 3.8 or higher. Tested on 3.8, 3.9, 3.10, 3.11, and 3.12.

### What Minecraft versions are supported?

- 1.21.11 (protocol 774)
- 26.1 (protocol 775)
- 26.2 (protocol 776)
- 26.3 (protocol 777)

### Can I run multiple bots?

Yes, but each needs:
- A unique username
- Its own copy of the script (or run from different directories for separate logs)

### How much bandwidth does it use?

Minimal. The bot skips most packet data and only processes essential packets. Typical usage is a few KB/s.

### Can it move around or interact with the world?

No. The bot only:
- Jumps in place
- Looks around
- Responds to teleports
- Auto-respawns

It cannot walk, mine, build, or interact with entities.

## Configuration

### How do I change the AFK action frequency?

Edit `MIN_GAP` and `MAX_GAP` in `bot.py`:

```python
MIN_GAP = 4.0   # Minimum seconds between actions
MAX_GAP = 10.0  # Maximum seconds between actions
```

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

## Troubleshooting

### The bot keeps disconnecting

Check the logs in `afk.log`. Common causes:
- Server restart (normal, will reconnect)
- Network issues
- Anti-AFK plugin (try less frequent actions)
- Wrong protocol version

### It says "online-mode" error

The server requires Microsoft authentication. This bot doesn't support that. Find an offline-mode server or ask the admin to disable online-mode.

### The bot doesn't respond to chat commands

This bot doesn't process chat commands. It only logs chat messages. It's designed for AFK presence, not interaction.

## Contributing

### Can I add features?

Yes! See [CONTRIBUTING.md](../CONTRIBUTING.md). Keep the zero-dependency philosophy.

### Can I use this code in my project?

Yes, it's MIT licensed. See [LICENSE](../LICENSE).
