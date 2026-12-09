
import hashlib, math, os, random, select, socket, struct, time, uuid, zlib

HOST = "bagelsmp.com"
PORT = 25565
NAME = "" #<-- username
PASSWORD = "" #smp password<~~~ /login 123321any
VERSION = "26.3"
MIN_GAP = 4.0
MAX_GAP = 10.0
RECONNECT = 1
LOGIN_DELAY = 3.0
VIEW_DISTANCE = 32
JUMP = True
USE_SRV = True
QUIET = False
CHUNKS_PER_TICK = 8.0
IO_BLOCK = 16384
MAX_HEADER = 262144
MAX_BORING = 8388608
MAX_LOG = 262144
LOG_BACKUPS = 1
TICK = 0.05

V774C = dict(chunk_finished=11, chunk_start=12, keep_alive=43, ping=59, position=70, login=48, system_chat=119, player_chat=63, kick=32, start_config=116, health=102, respawn=80, transfer=127, game_state=38, death=66, cookie_req=21, add_pack=79, remove_pack=78)
V774S = dict(tp_confirm=0, chat_cmd=6, chunk_received=10, client_cmd=11, tick_end=12, settings=13, config_ack=15, keep_alive=27, position=29, pos_look=30, look=31, flying=32, entity_action=41, player_input=42, loaded=43, pong=44, cookie_resp=20, pack_result=48)
V775C = dict(chunk_finished=11, chunk_start=12, keep_alive=44, ping=61, position=72, login=49, system_chat=121, player_chat=65, kick=32, start_config=118, health=104, respawn=82, transfer=129, game_state=38, death=68, cookie_req=21, add_pack=81, remove_pack=80)
V775S = dict(tp_confirm=0, chat_cmd=7, chunk_received=11, client_cmd=12, tick_end=13, settings=14, config_ack=16, keep_alive=28, position=30, pos_look=31, look=32, flying=33, entity_action=42, player_input=43, loaded=44, pong=45, cookie_resp=21, pack_result=49)
V777C = dict(V775C, keep_alive=45, ping=62, position=73, login=50, system_chat=124, player_chat=66, start_config=120, health=106, respawn=84, transfer=132, game_state=39, death=69, add_pack=82, remove_pack=81)
V777S = dict(V775S, pack_result=50)
VERSIONS = {
    "1.21.11": dict(proto=774, c=V774C, s=V774S),
    "26.1": dict(proto=775, c=V775C, s=V775S),
    "26.2": dict(proto=776, c=V775C, s=V775S),
    "26.3": dict(proto=777, c=V777C, s=V777S)
}
L_C = dict(disconnect=0, encrypt=1, success=2, compress=3, plugin_req=4, cookie_req=5)
L_S = dict(login_start=0, plugin_resp=2, ack=3, cookie_resp=4)
C_S = dict(settings=0, cookie_resp=1, finish=3, keep_alive=4, pong=5, known_packs=7, accept_coc=9, pack_result=6)

def vi(n):
    n &= 0xffffffff
    out = bytearray()
    while True:
        b = n & 127
        n >>= 7
        if n:
            out.append(b | 128)
        else:
            out.append(b)
            return bytes(out)

def st(text):
    b = text.encode("utf-8")
    return vi(len(b)) + b

def text_of(b):
    out, cur = [], bytearray()
    for ch in b:
        if 32 <= ch < 127 or ch >= 128:
            cur.append(ch)
        else:
            if len(cur) >= 2:
                out.append(cur.decode("utf-8", "ignore"))
            cur.clear()
    if len(cur) >= 2:
        out.append(cur.decode("utf-8", "ignore"))
    skip = {"text", "extra", "color", "bold", "italic", "translate", "with", "underlined", "strikethrough", "obfuscated", "clickEvent", "hoverEvent", "insertion", "font", "action", "value"}
    return " ".join(w for w in out if w not in skip).strip()

class Log:
    def __init__(self):
        self.path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "afk.log")
        self.f = None
        self.size = 0
        self.open()
    def open(self):
        try:
            if self.f:
                self.f.close()
            if os.path.exists(self.path) and os.path.getsize(self.path) >= MAX_LOG:
                for i in range(LOG_BACKUPS, 0, -1):
                    src = self.path + (".%d" % i)
                    dst = self.path + ".%d" % (i + 1)
                    if i == LOG_BACKUPS:
                        if os.path.exists(src):
                            os.remove(src)
                    elif os.path.exists(src):
                        os.replace(src, dst)
                os.replace(self.path, self.path + ".1")
            self.f = open(self.path, "a", buffering=1, encoding="utf-8")
            self.size = self.f.tell()
        except Exception:
            self.f = None
    def write(self, *args):
        line = time.strftime("%H:%M:%S") + " " + " ".join(str(x) for x in args)
        try:
            print(line, flush=True)
        except Exception:
            pass
        try:
            if self.f and self.size + len(line.encode("utf-8", "replace")) + 1 > MAX_LOG:
                self.open()
            if self.f:
                print(line, file=self.f)
                self.size += len(line.encode("utf-8", "replace")) + 1
        except Exception:
            self.f = None

LOG = Log()

class Buf:
    __slots__ = ("d", "p")
    def __init__(self, d):
        self.d = d
        self.p = 0
    def varint(self):
        n = sh = 0
        for _ in range(5):
            if self.p >= len(self.d):
                raise ValueError("short varint")
            b = self.d[self.p]
            self.p += 1
            n |= (b & 127) << sh
            if not b & 128:
                return n - (1 << 32) if n >= (1 << 31) else n
            sh += 7
        raise ValueError("oversized varint")
    def raw(self, n):
        if n < 0 or self.p + n > len(self.d):
            raise ValueError("short packet")
        r = self.d[self.p:self.p + n]
        self.p += n
        return r
    def string(self):
        return self.raw(self.varint()).decode("utf-8", "replace")
    def u(self, fmt):
        n = struct.calcsize(fmt)
        return struct.unpack(fmt, self.raw(n))[0]

class Reader:
    def __init__(self, sock):
        self.sock = sock
        self.buf = bytearray()
        self.left = -1
        self.dl = None
        self.pid = None
        self.decomp = None
        self.uncompressed = False
        self.out = None
        self.keep = False
        self.seen = 0
        self.peak = 0
        self.rx_bytes = 0
        self.discarded = 0
    def receive(self):
        want = IO_BLOCK if self.left < 0 else max(1, min(IO_BLOCK, self.left))
        data = self.sock.recv(want)
        if not data:
            raise ConnectionError("socket closed")
        self.buf += data
        self.rx_bytes += len(data)
        self.peak = max(self.peak, len(self.buf) + (len(self.out) if self.out is not None else 0))
    def take_varint(self):
        n = sh = 0
        for i, b in enumerate(self.buf[:5]):
            n |= (b & 127) << sh
            if not b & 128:
                del self.buf[:i + 1]
                return n - (1 << 32) if n >= (1 << 31) else n, i + 1
            sh += 7
        if len(self.buf) >= 5:
            raise ValueError("oversized varint")
        return None
    def read_id_plain(self):
        r = self.take_varint()
        if r is None:
            return False
        self.pid, used = r
        self.left -= used
        if self.left < 0:
            raise ValueError("truncated packet id")
        self.seen = used
        return True
    def read_id_compressed(self):
        while self.pid is None:
            if self.out is None:
                self.out = bytearray()
            if not self.buf:
                if self.left == 0:
                    raise ValueError("truncated compressed packet")
                self.receive()
            take = min(len(self.buf), self.left)
            part = bytes(self.buf[:take])
            del self.buf[:take]
            self.left -= take
            self.out += self.decomp.decompress(part, 5 - len(self.out))
            if self.decomp.unused_data:
                raise ValueError("trailing compressed data")
            b = Buf(self.out)
            try:
                self.pid = b.varint()
                self.seen = b.p
                del self.out[:b.p]
                self.seen += len(self.out)
                pending = self.decomp.unconsumed_tail
                if pending:
                    self.buf[:0] = pending
                    self.left += len(pending)
            except ValueError:
                if len(self.out) >= 5:
                    raise ValueError("bad compressed packet id")
                if self.left == 0:
                    raise ValueError("truncated compressed packet id")
        return True
    def select_packet(self, interesting):
        self.keep = bool(interesting(self.pid))
        if self.keep and self.dl is not None and self.dl > MAX_HEADER:
            raise ValueError("control packet too large")
        if not self.keep and self.out is not None:
            self.discarded += len(self.out)
            self.out.clear()
        if self.out is None:
            self.out = bytearray()
    def drain_compressed(self, part):
        produced = 0
        while True:
            if self.keep:
                limit = MAX_HEADER - len(self.out)
                block = self.decomp.decompress(part, limit + 1)
                self.out += block
                if self.decomp.unconsumed_tail or len(self.out) > MAX_HEADER:
                    raise ValueError("control packet too large")
            else:
                block = self.decomp.decompress(part, IO_BLOCK)
                self.discarded += len(block)
            produced += len(block)
            self.seen += len(block)
            if self.seen > self.dl:
                raise ValueError("declared length exceeded")
            if self.decomp.unused_data:
                raise ValueError("trailing compressed data")
            part = self.decomp.unconsumed_tail
            if not part:
                break
        return produced
    def finish_compressed(self):
        while True:
            block = self.decomp.decompress(b"", IO_BLOCK)
            if not block:
                break
            self.seen += len(block)
            if self.keep:
                self.out += block
                if len(self.out) > MAX_HEADER:
                    raise ValueError("control packet too large")
            else:
                self.discarded += len(block)
        tail = self.decomp.flush()
        self.seen += len(tail)
        if self.keep:
            self.out += tail
        else:
            self.discarded += len(tail)
        if not self.decomp.eof or self.seen != self.dl or len(self.out) > MAX_HEADER:
            raise ValueError("invalid compressed payload")
    def begin_packet(self, threshold, interesting):
        while True:
            if self.left < 0:
                r = self.take_varint()
                if r is None:
                    self.receive()
                    continue
                n, _ = r
                if n <= 0 or n > MAX_BORING:
                    raise ValueError("invalid frame length %d" % n)
                self.left = n
                self.dl = None
            if threshold >= 0 and self.dl is None and not self.uncompressed:
                if not self.buf:
                    self.receive()
                    continue
                r = self.take_varint()
                if r is None:
                    if self.left <= len(self.buf):
                        raise ValueError("bad compression header")
                    self.receive()
                    continue
                self.dl, used = r
                self.left -= used
                if self.dl < 0 or self.dl > MAX_BORING or self.left < 0:
                    raise ValueError("invalid uncompressed length")
                if self.dl:
                    if self.dl < threshold:
                        raise ValueError("invalid compressed threshold")
                    self.decomp = zlib.decompressobj()
                else:
                    self.uncompressed = True
            if self.decomp is not None and self.pid is None:
                self.read_id_compressed()
                self.select_packet(interesting)
            elif self.decomp is None and self.pid is None:
                if not self.buf:
                    self.receive()
                    continue
                if not self.read_id_plain():
                    continue
                self.select_packet(interesting)
            if self.decomp is None:
                if self.left:
                    if not self.buf:
                        self.receive()
                        continue
                    take = min(len(self.buf), self.left)
                    if self.keep:
                        self.out += self.buf[:take]
                        if len(self.out) > MAX_HEADER:
                            raise ValueError("control packet too large")
                    else:
                        self.discarded += take
                    del self.buf[:take]
                    self.left -= take
                    if self.left:
                        continue
            else:
                if self.left:
                    if not self.buf:
                        self.receive()
                        continue
                    take = min(len(self.buf), self.left)
                    part = bytes(self.buf[:take])
                    del self.buf[:take]
                    self.left -= take
                    self.drain_compressed(part)
                    if self.left:
                        continue
                self.finish_compressed()
            pid = self.pid
            payload = bytes(self.out) if self.keep else None
            self.left = -1
            self.dl = None
            self.pid = None
            self.decomp = None
            self.uncompressed = False
            self.out = None
            self.keep = False
            self.seen = 0
            return pid, payload

def srv_lookup(host):
    name = "_minecraft._tcp." + host
    q = bytearray(struct.pack(">HHHHHH", random.randint(0, 65535), 0x0100, 1, 0, 0, 0))
    for part in name.split("."):
        q += bytes([len(part)]) + part.encode()
    q += b"\x00" + struct.pack(">HH", 33, 1)
    servers = []
    try:
        with open("/etc/resolv.conf") as f:
            for line in f:
                if line.startswith("nameserver"):
                    servers.append(line.split()[1])
    except Exception:
        pass
    servers += ["1.1.1.1", "8.8.8.8"]
    for ns in servers[:3]:
        so = None
        try:
            so = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
            so.settimeout(1.5)
            so.sendto(bytes(q), (ns, 53))
            r = so.recv(4096)
            if len(r) < 12 or r[:2] != q[:2]:
                continue
            an = struct.unpack(">H", r[6:8])[0]
            p = len(q)
            best = None
            for _ in range(an):
                seen = 0
                while p < len(r) and r[p] and seen < 128:
                    if r[p] >= 0xc0:
                        p += 2
                        break
                    p += r[p] + 1
                    seen += 1
                else:
                    p += 1
                if p + 10 > len(r):
                    break
                typ, _, _, rdl = struct.unpack(">HHIH", r[p:p + 10])
                p += 10
                if p + rdl > len(r):
                    break
                if typ == 33 and rdl >= 7:
                    prio, _, port = struct.unpack(">HHH", r[p:p + 6])
                    t = p + 6
                    labels = []
                    jumps = 0
                    while t < len(r) and r[t] and jumps < 32:
                        if r[t] >= 0xc0:
                            t = struct.unpack(">H", r[t:t + 2])[0] & 0x3fff
                            jumps += 1
                            continue
                        n = r[t]
                        labels.append(r[t + 1:t + 1 + n].decode("ascii", "ignore"))
                        t += n + 1
                    if labels and (best is None or prio < best[0]):
                        best = (prio, ".".join(labels), port)
                p += rdl
            if best:
                return best[1], best[2]
            return None
        except Exception:
            pass
        finally:
            if so:
                so.close()
    return None

class Bot:
    def __init__(self):
        self.version = VERSION
        self.v = VERSIONS[self.version]
        self.sock = None
        self.reader = None
        self.threshold = -1
        self.state = "login"
        self.x = self.y = self.z = 0.0
        self.yaw = self.pitch = 0.0
        self.spawned = False
        self.login_at = 0.0
        self.next_afk = 0.0
        self.next_idle = 0.0
        self.jump_release = 0.0
        self.next_tick = 0.0
        self.steps = []
        self.respawn_at = 0.0
        self.dead_since = 0.0
        self.last_rx = 0.0
        self.need_loaded = False
        self.tp_times = []
        self.quiet_until = 0.0
        self.loops = 0
        self.landing = 0.0
        self.position_pending = False
        self.pending_tp = None
        self.pending_spawn = False
        self.batch_start = 0.0
        self.batch_average = 2.0
        self.batch_weight = 1
        self.interesting_set = set(self.v["c"].values())
    def interesting(self, pid):
        return self.state != "play" or pid in self.interesting_set
    def send_raw(self, pid, body=b""):
        data = vi(pid) + body
        if self.threshold >= 0:
            if len(data) >= self.threshold:
                data = vi(len(data)) + zlib.compress(data, 1)
            else:
                data = b"\x00" + data
        self.sock.sendall(vi(len(data)) + data)
    def end_tick(self):
        if self.state == "play":
            self.send_raw(self.v["s"]["tick_end"])
            self.position_pending = False
    def send(self, pid, body=b"", position=False):
        if position and self.position_pending:
            self.end_tick()
        self.send_raw(pid, body)
        if position:
            self.position_pending = True
    def move(self, on_ground=True):
        self.send(self.v["s"]["pos_look"], struct.pack(">dddffB", self.x, self.y, self.z, self.yaw, self.pitch, int(on_ground)), True)
    def look(self):
        self.send(self.v["s"]["look"], struct.pack(">ffB", self.yaw, self.pitch, 1))
    def send_settings(self):
        pid = C_S["settings"] if self.state == "config" else self.v["s"]["settings"]
        body = st("en_us") + struct.pack(">b", VIEW_DISTANCE) + vi(0) + b"\x01\x7f" + vi(1) + b"\x00\x01" + vi(2)
        self.send(pid, body)
    def reset_connection(self):
        self.threshold = -1
        self.state = "login"
        self.spawned = False
        self.login_at = 0.0
        self.next_afk = 0.0
        self.next_idle = 0.0
        self.steps.clear()
        self.respawn_at = 0.0
        self.dead_since = 0.0
        self.need_loaded = False
        self.tp_times.clear()
        self.quiet_until = 0.0
        self.loops = 0
        self.landing = 0.0
        self.position_pending = False
        self.pending_tp = None
        self.pending_spawn = False
        self.batch_start = 0.0
        self.batch_average = 2.0
        self.batch_weight = 1
    def connect(self):
        host, port = HOST, PORT
        if USE_SRV and port == 25565:
            r = srv_lookup(host)
            if r:
                host, port = r
                LOG.write("SRV ->", host, port)
        LOG.write("connecting", host, port, "as", NAME, "(%s / proto %d / view %d)" % (self.version, self.v["proto"], VIEW_DISTANCE))
        self.reset_connection()
        self.sock = socket.create_connection((host, port), timeout=30)
        self.sock.setsockopt(socket.IPPROTO_TCP, socket.TCP_NODELAY, 1)
        self.sock.settimeout(None)
        self.reader = Reader(self.sock)
        self.last_rx = time.monotonic()
        hs = vi(self.v["proto"]) + st(host) + struct.pack(">H", port) + vi(2)
        self.send_raw(0, hs)
        off = uuid.UUID(bytes=hashlib.md5(("OfflinePlayer:" + NAME).encode()).digest())
        u = bytearray(off.bytes)
        u[6] = (u[6] & 15) | 48
        u[8] = (u[8] & 63) | 128
        self.send_raw(L_S["login_start"], st(NAME) + bytes(u))
    def acknowledge_batch(self, size):
        now = time.monotonic()
        if size > 0 and self.batch_start:
            elapsed_ms = max(0.001, (now - self.batch_start) * 1000.0)
            sample = elapsed_ms / size
            sample = min(max(sample, self.batch_average / 3.0), self.batch_average * 3.0)
            self.batch_average = (self.batch_average * self.batch_weight + sample) / (self.batch_weight + 1)
            self.batch_weight = min(49, self.batch_weight + 1)
        rate = 7.0 / self.batch_average
        if not math.isfinite(rate) or rate <= 0:
            rate = CHUNKS_PER_TICK
        rate = min(64.0, max(0.01, rate))
        self.send(self.v["s"]["chunk_received"], struct.pack(">f", rate))
        self.batch_start = 0.0
    def on_login(self, pid, b):
        if pid == L_C["disconnect"]:
            raise ConnectionError("login disconnect: " + b.string())
        if pid == L_C["encrypt"]:
            raise RuntimeError("server is online-mode; Microsoft authentication is required")
        if pid == L_C["compress"]:
            self.threshold = b.varint()
            self.reader.threshold = self.threshold
        elif pid == L_C["success"]:
            LOG.write("login ok, entering configuration")
            self.send(L_S["ack"])
            self.state = "config"
            self.send_settings()
        elif pid == L_C["plugin_req"]:
            self.send(L_S["plugin_resp"], vi(b.varint()) + b"\x00")
        elif pid == L_C["cookie_req"]:
            self.send(L_S["cookie_resp"], st(b.string()) + b"\x00")
    def on_config(self, pid, b):
        late = self.v["proto"] >= 777
        if pid == 0:
            self.send(C_S["cookie_resp"], st(b.string()) + b"\x00")
        elif pid == 2:
            raise ConnectionError("config disconnect: " + text_of(b.d[b.p:]))
        elif pid == 4:
            self.send(C_S["keep_alive"], b.raw(8))
        elif pid == 5:
            self.send(C_S["pong"], b.raw(4))
        elif pid == (15 if late else 14):
            self.send(C_S["known_packs"], vi(0))
        elif pid == (20 if late else 19):
            self.send(C_S["accept_coc"])
        elif pid == (12 if late else 11):
            LOG.write("configuration transfer ignored:", b.string()[:120])
        elif pid == 3:
            self.send(C_S["finish"])
            self.state = "play"
            self.position_pending = False
            self.next_tick = time.monotonic()
            LOG.write("entering play state")
    def confirm_teleport(self):
        if not self.pending_tp:
            return
        tid, x, y, z, yaw, pitch = self.pending_tp
        body = vi(tid)
        if self.v["proto"] >= 777:
            body += struct.pack(">dddff", x, y, z, yaw, pitch)
        self.send(self.v["s"]["tp_confirm"], body)
        self.x, self.y, self.z, self.yaw, self.pitch = x, y, z, yaw, pitch
        self.steps.clear()
        self.jump_release = 0.0
        now = time.monotonic()
        self.tp_times = [q for q in self.tp_times if now - q < 1.0] + [now]
        if len(self.tp_times) > 6 and now >= self.quiet_until:
            self.quiet_until = now + 20.0
            self.loops += 1
            LOG.write("setback loop -> quiet 20s (#%d)" % self.loops)
            if self.loops >= 4:
                raise ConnectionError("setback loop persists -> reconnect")
        self.pending_tp = None
        if now < self.quiet_until and self.spawned:
            self.pending_spawn = False
            return
        self.move(False)
        self.landing = now + TICK
        if self.pending_spawn:
            self.pending_spawn = False
            first = not self.spawned
            self.spawned = True
            if first or self.need_loaded:
                self.send(self.v["s"]["loaded"])
            self.need_loaded = False
            if first:
                self.login_at = now + LOGIN_DELAY
                self.next_afk = now + 5.0
                LOG.write("spawned at %.3f %.3f %.3f" % (self.x, self.y, self.z))
            else:
                self.next_afk = now + 3.0
                LOG.write("player_loaded after respawn")
        elif len(self.tp_times) <= 2:
            LOG.write("teleported to %.3f %.3f %.3f" % (self.x, self.y, self.z))
    def on_play(self, pid, b):
        c, sv = self.v["c"], self.v["s"]
        if pid == c["keep_alive"]:
            self.send(sv["keep_alive"], b.raw(8))
        elif pid == c["ping"]:
            self.send(sv["pong"], b.raw(4))
        elif pid == c["login"]:
            self.eid = b.u(">i")
            LOG.write("play login packet, eid", self.eid)
        elif pid == c["chunk_start"]:
            self.batch_start = time.monotonic()
        elif pid == c["chunk_finished"]:
            self.acknowledge_batch(b.varint())
        elif pid == c["respawn"]:
            self.steps.clear()
            self.dead_since = 0.0
            self.respawn_at = 0.0
            self.need_loaded = True
            LOG.write("respawn packet; waiting for position")
        elif pid == c["death"]:
            if not self.dead_since:
                self.dead_since = time.monotonic()
                self.respawn_at = self.dead_since + 1.5
                LOG.write("death screen -> respawning")
        elif pid == c["transfer"]:
            LOG.write("play transfer ignored:", b.string()[:120])
        elif pid == c["game_state"]:
            b.u(">B")
            b.u(">f")
        elif pid == c["position"]:
            tid = b.varint()
            x, y, z = b.u(">d"), b.u(">d"), b.u(">d")
            b.raw(24)
            yaw, pitch = b.u(">f"), b.u(">f")
            fl = b.u(">I")
            x = self.x + x if fl & 1 else x
            y = self.y + y if fl & 2 else y
            z = self.z + z if fl & 4 else z
            yaw = self.yaw + yaw if fl & 8 else yaw
            pitch = self.pitch + pitch if fl & 16 else pitch
            if not all(math.isfinite(q) for q in (x, y, z, yaw, pitch)):
                raise ValueError("invalid teleport")
            self.pending_tp = (tid, x, y, z, yaw, pitch)
            self.pending_spawn = self.pending_spawn or not self.spawned or self.need_loaded
        elif pid == c["start_config"]:
            self.send(sv["config_ack"])
            self.state = "config"
            self.spawned = False
            self.position_pending = False
            self.steps.clear()
            self.send_settings()
            LOG.write("server -> configuration again")
        elif pid == c["kick"]:
            raise ConnectionError("kicked: " + text_of(b.d[b.p:]))
        elif pid == c["health"]:
            hp = b.u(">f")
            if hp <= 0 and not self.respawn_at:
                self.respawn_at = time.monotonic() + 1.5
                self.dead_since = time.monotonic()
                LOG.write("died -> respawning")
            elif hp > 0:
                self.dead_since = 0.0
        elif pid in (c["system_chat"], c["player_chat"]):
            if not QUIET:
                t = text_of(b.d[b.p:])
                if t:
                    LOG.write("[chat]", t[:200])
        elif pid == c["cookie_req"]:
            self.send(sv["cookie_resp"], st(b.string()) + b"\x00")
        elif pid in (c["add_pack"], c["remove_pack"]):
            pack_id = b.raw(16)
            self.send(sv["pack_result"], pack_id + vi(3))
    def plan_afk(self):
        now = time.monotonic()
        if JUMP and random.random() < 0.45:
            self.send(self.v["s"]["player_input"], b"\x10")
            self.jump_release = now + 0.12
            if not QUIET:
                LOG.write("afk action: jump")
        else:
            self.yaw = (self.yaw + random.uniform(-120, 120)) % 360
            self.pitch = random.uniform(-25, 25)
            self.steps = [(now, 0, 0.0)]
            if not QUIET:
                LOG.write("afk action: look")
    def run_steps(self, now):
        while self.steps and self.steps[0][0] <= now:
            self.steps.pop(0)
            self.look()
        if self.jump_release and now >= self.jump_release:
            self.jump_release = 0.0
            self.send(self.v["s"]["player_input"], b"\x00")
    def tick(self, now):
        if now - self.last_rx > 60:
            raise ConnectionError("no data from server 60s -> reconnect")
        if self.state != "play":
            return
        self.confirm_teleport()
        if self.spawned:
            if self.login_at and now >= self.login_at:
                self.login_at = 0.0
                self.send(self.v["s"]["chat_cmd"], st("login " + PASSWORD))
                LOG.write("sent /login")
            if self.respawn_at and now >= self.respawn_at:
                self.respawn_at = now + 3.0
                self.send(self.v["s"]["client_cmd"], vi(0))
                LOG.write("sent respawn")
            if self.dead_since and now - self.dead_since > 12:
                raise ConnectionError("stuck dead -> reconnect")
            if now - self.last_rx > 40:
                raise ConnectionError("no data from server 40s -> reconnect")
            if self.dead_since or now < self.quiet_until:
                self.steps.clear()
                self.jump_release = 0.0
                self.send(self.v["s"]["player_input"], b"\x00")
            else:
                if self.landing and now >= self.landing:
                    self.landing = 0.0
                    fy = self.y - math.floor(self.y)
                    if 0 < fy < 0.3:
                        self.y = float(math.floor(self.y))
                    self.move(True)
                self.run_steps(now)
                if not self.steps and now >= self.next_afk:
                    self.plan_afk()
                    self.next_afk = now + random.uniform(MIN_GAP, MAX_GAP)
                if now >= self.next_idle:
                    self.next_idle = now + 1.0
                    if not self.steps:
                        self.send(self.v["s"]["flying"], b"\x01")
        self.end_tick()
    def loop(self):
        self.next_tick = time.monotonic()
        while True:
            now = time.monotonic()
            if now >= self.next_tick:
                self.tick(now)
                self.next_tick += TICK
                if self.next_tick < now - 0.25:
                    self.next_tick = now + TICK
            buffered = bool(self.reader.buf)
            timeout = max(0.0, min(TICK, self.next_tick - time.monotonic()))
            if not buffered:
                ready, _, _ = select.select([self.sock], [], [], timeout)
                if not ready:
                    continue
            packet = self.reader.begin_packet(self.threshold, self.interesting)
            if packet is not None:
                pid, payload = packet
                self.last_rx = time.monotonic()
                if payload is not None:
                    b = Buf(payload)
                    if self.state == "login":
                        self.on_login(pid, b)
                    elif self.state == "config":
                        self.on_config(pid, b)
                    else:
                        self.on_play(pid, b)
    def forever(self):
        failures = 0
        while True:
            try:
                self.connect()
                failures = 0
                self.loop()
            except KeyboardInterrupt:
                LOG.write("bye")
                return
            except Exception as e:
                failures += 1
                LOG.write("disconnected:", repr(e)[:300])
            finally:
                if self.sock:
                    try:
                        self.sock.close()
                    except Exception:
                        pass
            delay = min(300.0, RECONNECT * max(1, failures))
            LOG.write("reconnect in %.0fs" % delay)
            time.sleep(delay)

def main():
    Bot().forever()

if __name__ == "__main__":
    main()