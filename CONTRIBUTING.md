# Contributing to Minecraft AFK Bot

Thank you for your interest in contributing! This guide will help you get started.

## Table of Contents

- [Code of Conduct](#code-of-conduct)
- [How Can I Contribute?](#how-can-i-contribute)
- [Development Setup](#development-setup)
- [Coding Guidelines](#coding-guidelines)
- [Commit Guidelines](#commit-guidelines)
- [Pull Request Process](#pull-request-process)
- [Reporting Bugs](#reporting-bugs)
- [Suggesting Features](#suggesting-features)

---

## Code of Conduct

This project follows the [Contributor Covenant Code of Conduct](CODE_OF_CONDUCT.md). By participating, you agree to uphold this code. Please report unacceptable behavior to the maintainers.

---

## How Can I Contribute?

### Reporting Bugs

- Use the [Bug Report template](https://github.com/zyqelith/minecraft-afk-bot/issues/new?template=bug_report.yml)
- Include Python version, OS, and server version
- Attach relevant log excerpts (remove passwords!)
- Describe steps to reproduce

### Suggesting Features

- Use the [Feature Request template](https://github.com/zyqelith/minecraft-afk-bot/issues/new?template=feature_request.yml)
- Explain the problem your feature solves
- Consider if it fits the zero-dependency philosophy
- Provide examples or mockups if applicable

### Improving Documentation

- Fix typos, clarify explanations
- Add examples or use cases
- Translate documentation (open an issue first)
- Improve code comments

### Writing Code

- Fix bugs
- Implement requested features
- Improve performance
- Add protocol version support

---

## Development Setup

### Prerequisites

- Python 3.8+
- Git
- A local offline-mode Minecraft server for testing

### Setup

```bash
# Fork and clone
git clone https://github.com/YOUR_USERNAME/minecraft-afk-bot.git
cd minecraft-afk-bot

# Add upstream remote
git remote add upstream https://github.com/zyqelith/minecraft-afk-bot.git

# Create a branch
git checkout -b feature/your-feature-name
```

### Testing Locally

1. Set up a local Minecraft server with `online-mode=false`
2. Configure `bot.py` to connect to `localhost`
3. Run the bot and verify behavior
4. Test edge cases (disconnects, deaths, teleports)

---

## Coding Guidelines

### Philosophy

- **Zero dependencies** — Standard library only, no exceptions
- **Single file** — Keep everything in `bot.py`
- **Readable** — Clear variable names, logical flow
- **Robust** — Handle errors gracefully, never crash silently

### Code Style

```python
# Use clear, descriptive names
def acknowledge_batch(self, size):
    ...

# Keep functions focused
def on_login(self, pid, b):
    if pid == L_C["disconnect"]:
        raise ConnectionError("login disconnect: " + b.string())
    ...

# Use constants for magic numbers
MAX_HEADER = 262144
TICK = 0.05

# Handle errors explicitly
try:
    self.sock.close()
except Exception:
    pass
```

### What to Avoid

- External dependencies (even optional ones)
- Breaking changes to configuration format
- Removing error handling
- Adding features that require authentication

---

## Commit Guidelines

### Format

```
type: short description

Longer description if needed.
```

### Types

- `feat:` — New feature
- `fix:` — Bug fix
- `docs:` — Documentation only
- `refactor:` — Code change that neither fixes nor adds
- `perf:` — Performance improvement
- `test:` — Adding tests
- `chore:` — Maintenance tasks

### Examples

```
feat: add support for protocol 778

fix: handle connection reset during login

docs: update configuration examples

refactor: simplify packet reading logic
```

---

## Pull Request Process

### Before Submitting

1. **Test thoroughly** on a local server
2. **Check syntax** — `python -m py_compile bot.py`
3. **Update docs** if you changed behavior
4. **Rebase** on latest main if needed

### Submitting

1. Push your branch to your fork
2. Open a PR against `main`
3. Fill out the PR template completely
4. Link any related issues

### Review Process

- Maintainers will review within a few days
- Address feedback by pushing new commits
- Once approved, maintainers will merge

### After Merging

- Delete your branch
- Sync your fork: `git pull upstream main`

---

## Reporting Bugs

### Good Bug Reports Include

1. **Clear title** — "Bot disconnects when server sends resource pack"
2. **Environment** — Python 3.11, Windows 11, server 26.3
3. **Steps to reproduce** — Numbered list
4. **Expected behavior** — What should happen
5. **Actual behavior** — What actually happens
6. **Logs** — Relevant excerpts with timestamps

### Example

```
Title: Bot crashes when receiving large chat message

Environment:
- Python 3.11.5
- Windows 11
- Server version 26.3

Steps:
1. Connect to server
2. Have another player send a message > 200 characters
3. Bot crashes with ValueError

Expected: Bot logs truncated message
Actual: Bot crashes

Logs:
17:45:23 disconnected: ValueError('control packet too large')
```

---

## Suggesting Features

### Good Feature Requests Include

1. **Problem statement** — What pain point does this solve?
2. **Proposed solution** — How should it work?
3. **Alternatives** — Other approaches considered
4. **Compatibility** — Does it fit zero-dependency philosophy?

### Features We Won't Add

- Microsoft/Mojang authentication
- External dependencies
- World interaction (mining, building)
- Chat bot functionality
- GUI interface

---

## Questions?

- Open a [Question issue](https://github.com/zyqelith/minecraft-afk-bot/issues/new?template=question.yml)
- Check [existing discussions](https://github.com/zyqelith/minecraft-afk-bot/discussions)

Thank you for contributing! 🎉
