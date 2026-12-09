# Protocol Implementation

Technical documentation of the Minecraft protocol implementation.

## Overview

The bot implements Minecraft Java Edition protocol directly over TCP sockets using only Python's standard library. No external dependencies like `minecraft-protocol` or `pyCraft` are required.

## Connection Flow

```
┌─────────┐     ┌─────────┐     ┌─────────┐     ┌─────────┐
│   TCP   │ ──▶ │  Login  │ ──▶ │ Config  │ ──▶ │  Play   │
│ Connect │     │  State  │     │  State  │     │  State  │
└─────────┘     └─────────┘     └─────────┘     └─────────┘
```

### 1. Handshake

```python
hs = vi(protocol) + st(host) + struct.pack(">H", port) + vi(2)
send_raw(0, hs)
```

- Packet ID: `0x00`
- Fields: Protocol Version (VarInt), Server Address (String), Port (u16), Next State (VarInt=2)

### 2. Login Start

```python
uuid = offline_uuid(NAME)
send_raw(L_S["login_start"], st(NAME) + uuid.bytes)
```

- Generates offline-mode UUID: `MD5("OfflinePlayer:" + name)`
- Sets UUID version to 3 and variant to IETF

### 3. Compression

If server sends `Set Compression`, all subsequent packets use zlib compression:

```
┌─────────────┬──────────────────┬─────────────────┐
│ Packet Len  │ Uncompressed Len │ Compressed Data │
│  (VarInt)   │    (VarInt)      │                 │
└─────────────┴──────────────────┴─────────────────┘
```

### 4. Configuration State

Handles server configuration including:
- Known packs negotiation
- Cookie requests
- Resource pack acceptance
- Registry data (skipped)

### 5. Play State

Main gameplay loop handling:
- Keep-alive responses
- Teleport confirmation
- Chunk batch acknowledgment
- Health monitoring
- Chat messages

## Packet Handling

### Reader Class

Streaming packet reader with:
- Incremental decompression
- Packet filtering (skip uninteresting packets)
- Memory-efficient buffering
- Bounds checking

### Interesting Packets

Only these packets are fully parsed in play state:

```python
interesting_set = {
    chunk_finished, chunk_start, keep_alive, ping,
    position, login, system_chat, player_chat,
    kick, start_config, health, respawn,
    transfer, game_state, death, cookie_req,
    add_pack, remove_pack
}
```

All other packets are discarded without full parsing.

## AFK Actions

### Jump

```python
send(player_input, b"\x10")  # Jump pressed
# ... 120ms later ...
send(player_input, b"\x00")  # Jump released
```

### Look

```python
yaw = (yaw + random.uniform(-120, 120)) % 360
pitch = random.uniform(-25, 25)
send(look, struct.pack(">ffB", yaw, pitch, 1))
```

## Error Recovery

### Setback Loop Detection

Tracks teleport frequency. If more than 6 teleports occur within 1 second:

1. Enter quiet mode for 20 seconds
2. After 4 consecutive loops, force reconnect

### Death Recovery

1. Detect health ≤ 0 or death packet
2. Wait 1.5 seconds
3. Send respawn command
4. If stuck dead for 12 seconds, reconnect

### Timeout Detection

- No data for 40 seconds while spawned → reconnect
- No data for 60 seconds otherwise → reconnect

## Version Differences

Packet IDs change between versions. The bot maintains lookup tables:

```python
VERSIONS = {
    "1.21.11": dict(proto=774, c=V774C, s=V774S),
    "26.1": dict(proto=775, c=V775C, s=V775S),
    "26.2": dict(proto=776, c=V775C, s=V775S),
    "26.3": dict(proto=777, c=V777C, s=V777S),
}
```

Key differences in protocol 777:
- Teleport confirm includes position data
- Additional configuration packets
- Updated packet IDs
