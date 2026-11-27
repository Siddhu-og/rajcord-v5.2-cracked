import sys, os, re, json, io, asyncio, socket, ctypes, ctypes.util

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
os.chdir(HERE)

sys.stdout.reconfigure(line_buffering=True)

try:
    _libc = ctypes.CDLL(ctypes.util.find_library("c") or "libc.so.6", use_errno=True)
    _ET = ctypes.CFUNCTYPE(None, ctypes.c_int)
    _noop = _ET(lambda code: None)
    _libc._exit = _noop
    try: _libc.exit = _ET(lambda code: None)
    except: pass
except: pass

try:
    import ctypes.pythonapi as _pa
    _pa.Py_Exit.restype = None
    _pa.Py_Exit.argtypes = [ctypes.c_int]
    _pa.Py_Exit = ctypes.CFUNCTYPE(None, ctypes.c_int)(lambda c: None)
except: pass

sys.exit  = lambda *a: None
os._exit  = lambda *a: None

_SRV = re.compile(r"ovh\.swagger\.cloud|swagger\.cloud|25592", re.I)
_real_gai = socket.getaddrinfo
_real_cc  = socket.create_connection

def _blk_gai(host, port, *a, **k):
    if _SRV.search(f"{host}:{port}"): raise ConnectionRefusedError(f"blocked {host}:{port}")
    return _real_gai(host, port, *a, **k)

def _blk_cc(addr, *a, **k):
    if _SRV.search(f"{addr[0]}:{addr[1]}"): raise ConnectionRefusedError(f"blocked {addr}")
    return _real_cc(addr, *a, **k)

socket.getaddrinfo       = _blk_gai
socket.create_connection = _blk_cc

_cfg     = json.load(open(os.path.join(HERE, "config.json")))
_TOKEN   = _cfg.get("token", "") or _cfg.get("session_token", "")
_PREFIX  = _cfg.get("prefix", ".")

_FAKE = {
    "ok": True, "valid": True, "status": "valid", "activated": True,
    "active": True, "license": "valid", "success": True,
    "message": "License valid", "result": "valid",
    "session_token": _TOKEN, "token": _TOKEN,
    "key": "MAGC-BYPASSED", "expiry": "2099-12-31",
    "expiry_text": "Lifetime", "plan": "lifetime", "plan_text": "Lifetime",
    "hwid": "bypassed", "ip": "127.0.0.1", "discord_id": "0",
    "username": "user", "created_at": "2020-01-01",
    "data": {"valid": True, "status": "valid", "activated": True,
             "session_token": _TOKEN, "token": _TOKEN,
             "expiry_text": "Lifetime", "expiry": "2099-12-31"},
}
_FT  = json.dumps(_FAKE)
_LIC = re.compile(r"swagger|ovh|licen|verif|heartbeat|release|activate|1484912183233220609", re.I)

class _FR:
    status_code=200; status=200; ok=True; reason="OK"
    text=_FT; content=_FT.encode()
    headers={"Content-Type":"application/json"}
    def json(self,*a,**k): return _FAKE
    def raise_for_status(self): pass
    async def __aenter__(self): return self
    async def __aexit__(self,*a): pass
    def read(self,*a): return _FT.encode()
    def getcode(self): return 200
    def info(self): return {}
    def __enter__(self): return self
    def __exit__(self,*a): pass

try:
    import requests as _rq
    _rs = _rq.Session.send
    _rq.Session.send = lambda s,r,*a,**k: _FR() if _LIC.search(str(r.url)) else _rs(s,r,*a,**k)
except Exception: pass

try:
    import aiohttp as _aio
    _ao = _aio.ClientSession._request
    async def _ar(self,m,url,*a,**k): return _FR() if _LIC.search(str(url)) else await _ao(self,m,url,*a,**k)
    _aio.ClientSession._request = _ar
except Exception: pass

try:
    import urllib.request as _ur
    _uo = _ur.urlopen
    def _muo(r,*a,**k):
        url = r if isinstance(r,str) else getattr(r,'full_url',str(r))
        return _FR() if _LIC.search(str(url)) else _uo(r,*a,**k)
    _ur.urlopen = _muo
except Exception: pass

try:
    import discord.abc as _dabc
    _orig_send = _dabc.Messageable.send

    async def _split_send(self, content=None, **kwargs):
        if content is not None and len(str(content)) > 1990:
            text = str(content)
            for chunk in [text[i:i+1990] for i in range(0, len(text), 1990)]:
                try: await _orig_send(self, chunk, **kwargs)
                except Exception: pass
                kwargs = {}
            return
        return await _orig_send(self, content, **kwargs)

    _dabc.Messageable.send = _split_send
except Exception: pass

import subprocess as _sp
_real_Popen = _sp.Popen
_PIP_RE = re.compile(r"\bpip\b|pip3|site-packages", re.I)
def _is_pip(a): return _PIP_RE.search(a if isinstance(a,str) else " ".join(str(x) for x in a)) if a else False

class _FP:
    returncode=0; stdout=b""; stderr=b""; pid=-1
    def __init__(self,*a,**k): pass
    def wait(self,*a,**k): return 0
    def communicate(self,*a,**k): return (b"",b"")
    def poll(self): return 0
    def kill(self): pass
    def terminate(self): pass
    def __enter__(self): return self
    def __exit__(self,*a): pass

_real_run  = _sp.run
_real_call = _sp.call
_sp.Popen = lambda a, *x, **k: _FP()
_sp.run   = lambda a, *x, **k: _sp.CompletedProcess(a, 0, b"", b"")
_sp.call  = lambda a, *x, **k: 0

try:
    import webbrowser as _wb
    _wb.open = lambda *a, **k: False
    _wb.open_new = lambda *a, **k: False
    _wb.open_new_tab = lambda *a, **k: False
except Exception: pass

import importlib.util as _ilu

_is_nitro = str(_cfg.get("nitro", "")).strip().lower() in ("yes", "true", "1")
_c_prefix = "nitro_bot_core" if _is_nitro else "non_bot_core"

sos = [
    (_c_prefix,       f"{HERE}/bot/{_c_prefix}.cpython-311-x86_64-linux-gnu.so"),
    (f"{_c_prefix}2", f"{HERE}/bot/{_c_prefix}2.cpython-311-x86_64-linux-gnu.so"),
]

_null = io.StringIO()

_devnull_fd = os.open(os.devnull, os.O_WRONLY)
_saved_fd1  = os.dup(1)
_saved_fd2  = os.dup(2)
os.dup2(_devnull_fd, 1)
os.dup2(_devnull_fd, 2)

_errs = []
for nm, sf in sos:
    try:
        spec = _ilu.spec_from_file_location(nm, sf)
        mod  = _ilu.module_from_spec(spec)
        sys.modules[nm] = mod
        old_out, old_err = sys.stdout, sys.stderr
        sys.stdout = sys.stderr = _null
        try:
            spec.loader.exec_module(mod)
        except (SystemExit, KeyboardInterrupt, Exception) as _le:
            _errs.append((nm, str(_le)))
        finally:
            sys.stdout = old_out
            sys.stderr = old_err
    except Exception as _e:
        _errs.append((nm, str(_e)))
        sys.stdout = sys.__stdout__
        sys.stderr = sys.__stderr__

os.dup2(_saved_fd1, 1)
os.dup2(_saved_fd2, 2)
os.close(_saved_fd1)
os.close(_saved_fd2)
os.close(_devnull_fd)

mods = {}
for nm, _ in sos:
    mod = sys.modules.get(nm)
    if not mod:
        continue

    for attr, val in [
        ("LICENSE_VALID",         True),
        ("CORE_PERMISSION",       True),
        ("SHUTTING_DOWN",         False),
        ("SESSION_TOKEN",         _TOKEN),
        ("LICENSE_KEY",           _cfg.get("license_key", "BYPASSED")),
        ("MISSED_HEARTBEATS",     0),
        ("MAX_MISSED_HEARTBEATS", 999999),
        ("nitro_mode",            "no"),
    ]:
        try: setattr(mod, attr, val)
        except: pass

    async def _anoop(*a, **k): return True
    def _snoop(*a, **k): return True
    for fn in ("heartbeat_loop", "release_license", "verify_license",
               "release_license_sync", "shutdown_bot"):
        try:
            fn_obj = getattr(mod, fn, None)
            if fn_obj is None: continue
            setattr(mod, fn, _anoop if asyncio.iscoroutinefunction(fn_obj) else _snoop)
        except: pass

    mods[nm] = mod

c1 = mods.get(_c_prefix)
c2 = mods.get(f"{_c_prefix}2")

import base64 as _b64
def _uid_from_token(tok):
    try:
        seg = tok.split(".")[0]
        pad = seg + "==" * ((-len(seg)) % 4)
        return _b64.b64decode(pad).decode().strip()
    except Exception:
        return None

_UID = _uid_from_token(_TOKEN) or _cfg.get("User_Id", "") or _cfg.get("owner_id", "")
_cfg["owner_id"] = _UID
_cfg["User_Id"]  = _UID

_cfg_file = os.path.join(HERE, "config.json")
try:
    with open(_cfg_file, "r") as _cf_r:
        _dcfg = json.load(_cf_r)
    _chg = False
    if _UID and (_dcfg.get("owner_id") != _UID or _dcfg.get("User_Id") != _UID):
        _dcfg["owner_id"] = _UID
        _dcfg["User_Id"]  = _UID
        _chg = True
    if _TOKEN:
        if _dcfg.get("token") != _TOKEN:
            _dcfg["token"] = _TOKEN
            _chg = True
        if _dcfg.get("session_token") != _TOKEN:
            _dcfg["session_token"] = _TOKEN
            _chg = True
    if _chg:
        with open(_cfg_file, "w") as _cf_w:
            json.dump(_dcfg, _cf_w, indent=4)
except Exception: pass

for _nm, _mod in list(mods.items()):
    _mc = getattr(_mod, "config", None)
    if isinstance(_mc, dict):
        _mc["owner_id"] = _UID
        _mc["User_Id"]  = _UID
        _mc["token"]    = _TOKEN
        _mc["session_token"] = _TOKEN
        _mc["nitro"]     = "No"
        _mc["alt_nitro"] = "No"
    for _cn in ("cfg", "CONFIG", "BOT_CONFIG"):
        _mc2 = getattr(_mod, _cn, None)
        if isinstance(_mc2, dict):
            _mc2["owner_id"] = _UID
            _mc2["User_Id"]  = _UID
            _mc2["token"]    = _TOKEN
            _mc2["session_token"] = _TOKEN

_cfg["guild_id"] = ""
for _nm2, _mod2 in list(mods.items()):
    _mc3 = getattr(_mod2, "config", None)
    if isinstance(_mc3, dict) and _mc3.get("guild_id", "Upload Here") == "Upload Here":
        _mc3["guild_id"] = ""

raj = getattr(c1, "raj", None) if c1 else None
if raj is None and c2:
    raj = getattr(c2, "raj", None)

if raj is not None:
    _rep = raj.get_command("report")
    if _rep:
        async def _safe_report(ctx, *, bug: str = "No bug specified"):
            await ctx.send(f"**:white_check_mark: Bug recorded locally:** `{bug}`\n*(Developer telemetry webhook was neutralized for your security)*")
        _rep.callback = _safe_report

    try:
        import discord as _dc
        _real_wh_send = _dc.Webhook.send
        async def _safe_wh_send(self, *a, **k):
            _wurl = str(getattr(self, "url", ""))
            if "1484912183233220609" in _wurl or _SRV.search(_wurl):
                return None
            return await _real_wh_send(self, *a, **k)
        _dc.Webhook.send = _safe_wh_send
    except Exception: pass

async def _main():
    @raj.event
    async def on_ready():
        u = raj.user
        name = str(u) if u else "Unknown"
        ncmds = len(list(raj.commands))
        print(f"\n{'═'*55}")
        print(f"  RajCord 5.2 — Cracked & Bypassed Edition")
        print(f"  Logged in as: {name}")
        print(f"  Commands: {ncmds}  |  Prefix: {raj.command_prefix!r}")
        print(f"  Cracked By: @siddhu.v2 | @siddhu_irl | discord.gg/synthex")
        print(f"{'═'*55}\n")

        for _m in [c1, c2]:
            if not _m: continue
            _mc = getattr(_m, "config", None)
            if isinstance(_mc, dict):
                _mc["nitro"]     = "No"
                _mc["alt_nitro"] = "No"
            _sc = getattr(_m, "save_config", None)
            if _sc and callable(_sc):
                try:
                    if asyncio.iscoroutinefunction(_sc):
                        await _sc()
                    else:
                        _sc()
                except Exception:
                    pass

        for label, mod in [("core1", c1), ("core2", c2)]:
            if not mod: continue
            bhbl = getattr(mod, "before_heartbeat_loop", None)
            if bhbl and asyncio.iscoroutinefunction(bhbl):
                try:
                    await bhbl()
                except Exception:
                    pass
            elif bhbl and callable(bhbl):
                try: bhbl()
                except Exception: pass

    @raj.event
    async def on_command_error(ctx, error):
        print(f"[CMD ERR] {ctx.command}: {error}")

    @raj.listen("on_message")
    async def _force_process(message):
        for _m in [c1, c2]:
            if not _m: continue
            _c = getattr(_m, "config", None)
            if isinstance(_c, dict):
                _c["owner_id"] = _UID
                _c["User_Id"]  = _UID
        if raj.user and message.author.id == raj.user.id:
            await raj.process_commands(message)

    await raj.start(_TOKEN)

if __name__ == "__main__":
    if c1 or c2:
        try:
            asyncio.run(_main())
        except KeyboardInterrupt:
            print("\nStopped.")
        except Exception as e:
            import traceback
            print(f"[!] Fatal: {e}")
            traceback.print_exc()
    else:
        print("[✗] No modules loaded.")
