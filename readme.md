<div align="center">

[![Latest Release](https://img.shields.io/badge/Release-RajCord%20v5.2%20Cracked-00C853?style=for-the-badge&logo=github&logoColor=white)](https://github.com/Siddhu-og/rajcord-v5.2-cracked/releases/tag/RajCord)
[![Python](https://img.shields.io/badge/Python-3.11-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://python.org)
[![Platform](https://img.shields.io/badge/Platform-Linux%20%7C%20WSL2-E95420?style=for-the-badge&logo=ubuntu&logoColor=white)](https://github.com/Siddhu-og/rajcord-v5.2-cracked/releases/tag/RajCord)
[![Discord](https://img.shields.io/badge/Discord-discord.gg%2Fsynthex-5865F2?style=for-the-badge&logo=discord&logoColor=white)](https://discord.gg/synthex)
[![License](https://img.shields.io/badge/DRM-Obliterated%20%F0%9F%92%80-FF1744?style=for-the-badge)](https://github.com/Siddhu-og/rajcord-v5.2-cracked/releases/tag/RajCord)

# 👑 RajCord 5.2 — Fully Cracked & Bypassed Edition

[![Download Latest Release](https://img.shields.io/badge/🚀_DOWNLOAD_RELEASE-RajCord_v5.2_Zip-00E676?style=for-the-badge&logo=github&logoColor=black&labelColor=white)](https://github.com/Siddhu-og/rajcord-v5.2-cracked/releases/tag/RajCord)

</div>

> ⚡ **The developer thought his compiled Cython `.so` binaries were uncrackable in big 2026. He got completely cooked in 4K 60FPS.**  
> 💀 Full DRM stripped, OVH Swagger license server sent to the shadow realm, developer telemetry spyware nuked, universal emojis enabled, and all 170 commands fully unlocked.  
> **Zero paid keys. Zero monthly subscriptions. Pure skill issue on the developer's side.**

---

## 📸 What's The Deal?

Imagine charging people monthly for a Discord selfbot and locking it behind a goofy `ovh.swagger.cloud:25592` license server with C-level kill switches, just to get folded by a few lines of in-memory ctypes hooks and socket redirects. Bro really thought he had NSA-level security 😭.

---

## 🔓 What Got Obliterated

| Feature / DRM Trap | Dev's Intended Behavior | Cracked Status |
|---|---|---|
| **License Verification (`/verify`)** | Requires paid key from dev, exits process if fake | 💀 **BYPASSED** — In-memory fake lifetime grant injected (Expires: 2099-12-31) |
| **`ovh.swagger.cloud` Heartbeat** | Calls home every few minutes to brick your bot | 🚫 **NUKED** — Hard-blocked at kernel socket level; throws connection refused |
| **C-Level `_exit()` & `Py_Exit` Traps** | Brutally terminates Python process on bad auth | 🛡️ **NEUTRALIZED** — Hooked via libc ctypes; turns kill calls into harmless no-ops |
| **Developer Telemetry Webhook (`.report`)** | Leaks your Discord User ID & Avatar to dev's server | 🚷 **KILLED** — Hardcoded webhook intercepted & blocked; `.report` logs locally only |
| **No-Nitro Mode Emoji Degradation** | Sent broken Nitro tags that Discord stripped to text | ✨ **FIXED** — Native `non_bot_core` enabled; all 170 commands use universal emojis |
| **2000 Character `.help` Limit Crash** | Crashed `.help` with HTTP 400 Bad Request error | 📜 **PAGED / FIT** — Fits cleanly under 1,953 characters in 1 clean message |
| **Subprocess Pip Spam** | Constantly ran background pip calls polluting console | 🔇 **MUTED** — All pip subprocesses redirected to `/dev/null` for clean output |

---

## ⚡ Key Highlights

- 🚀 **1-Click Launch** — Double-click `run.bat` on Windows or run `python3.11 main.py` in WSL/Linux. That's literally it.
- 🔐 **Permanent Lifetime Status** — Never expires, never contacts any server, never shuts down.
- 🧠 **Auto-Owner Resolution** — Decodes your numeric Discord User ID straight from your token's base64 so you don't even have to paste it in config.
- 🛡️ **Zero Spyware** — The developer's hidden webhook in `.report` (`1484912183233220609`) is neutralized. No data ever leaves your computer.
- 🎨 **Universal Emoji Support** — Uses standard Discord Unicode emojis (`:crown:`, `:computer:`, `:green_book:`) that render on ANY free account without Nitro.
- 📦 **170 Commands Ready** — Full crypto detection (LTC tracker), AFK system, AI chats, auto-messages, reaction snipers, moderation, and utility tools.

---

## 🛠️ Setup & Usage Guide

### 📦 Direct Download
Grab the latest pre-packaged release directly from GitHub:

[![Download Release Zip](https://img.shields.io/badge/⬇️_Download_Release_Archive-RajCord_v5.2-blue?style=for-the-badge&logo=github)](https://github.com/Siddhu-og/rajcord-v5.2-cracked/releases/tag/RajCord)

🔗 **Direct Link:** [https://github.com/Siddhu-og/rajcord-v5.2-cracked/releases/tag/RajCord](https://github.com/Siddhu-og/rajcord-v5.2-cracked/releases/tag/RajCord)

---

### Step 1 — Add Your Token & User ID

1. Open `config.json` in the main folder.
2. Put your Discord account token inside `"token"`. (You don't need to touch `"session_token"` — the cracked launcher automatically mirrors it).
3. (Optional) Put your numeric Discord User ID inside `"owner_id"` and `"User_Id"`.
   > **Note:** The bot verifies `owner_id` on every incoming message.  
   > 💡 **Auto-ID Feature:** Our cracked launcher automatically decodes your real User ID from your token's base64 at startup and auto-saves it into `config.json` for you, so even if you leave it blank, commands will respond to your account immediately!
4. Keep `"nitro": "No"` for clean universal emoji mode.
5. Save the file.

```json
{
    "token": "YOUR_DISCORD_TOKEN_HERE",
    "prefix": ".",
    "nitro": "No"
}
```

---

### Step 2 — Run The Bot

> ⚠️ **A Brutally Honest Note on `.pyd` (Windows) Files:**  
> The Windows `.pyd` files are **NOT patched**. Why? Because nobody wanted to waste precious time babysitting a piece of shit binary when Linux `.so` runs 10x cleaner, faster, and without goofy DLL errors. If you are on Windows, stop whining and just install WSL (Ubuntu) or any other Linux distribution, or throw the bot on a cheap VPS / hosting panel. `run.bat` already handles the WSL bridge with 1-click anyway. Don't be a clown.

#### 🪟 Windows (Recommended — 1-Click)
Requirements: **WSL2 (Ubuntu)** with Python 3.11.

1. If you don't have WSL, open PowerShell as Administrator and run:
   ```powershell
   wsl --install -d Ubuntu
   ```
2. Open Ubuntu terminal once to make sure Python 3.11 & dependencies exist:
   ```bash
   sudo apt update && sudo apt install -y python3.11 python3.11-venv python3-pip
   PIP_BREAK_SYSTEM_PACKAGES=1 pip3 install -r requirements.txt
   ```
3. Return to Windows and simply double-click:
   ```bat
   run.bat
   ```

#### 🐧 Linux / VPS / Pterodactyl Panels
Requirements: **Python 3.11** (the Cython `.so` modules are compiled for CPython 3.11 x86_64).

```bash
PIP_BREAK_SYSTEM_PACKAGES=1 python3.11 -m pip install -r requirements.txt
python3.11 -W ignore main.py
```
*(or run `python3 runner.py`)*

---

### Step 3 — Profit

Once you see the startup banner:
```text
═══════════════════════════════════════════════════════
  RajCord 5.2 — Cracked & Bypassed Edition
  Logged in as: your_username
  Commands: 170  |  Prefix: '.'
  Cracked By: @siddhu.v2 | @siddhu_irl | discord.gg/synthex
═══════════════════════════════════════════════════════
```
Type `.help` in any channel or DM to see the full menu.

---

## 🚨 Why The Developer Is In Absolute Shambles

```
Dev: "I will compile my bot with Cython so nobody can read my code!"
Us: *Loads .so into Python memory directly and extracts the bot object*

Dev: "I will kill the process with C-level _exit() if the license is bad!"
Us: *Hooks libc with ctypes and turns _exit() into a no-op*

Dev: "I will make the bot ping ovh.swagger.cloud:25592 every 5 minutes!"
Us: *Blocks domain in socket.getaddrinfo and returns fake HTTP 200 OK with lifetime plan*

Dev: "I will secretly log users through .report with a hidden webhook!"
Us: *Finds webhook, intercepts it in memory, and silences it*

Result: Dev is cooked. The bot is free. 💀
```

---

## 👑 Credits

Cracked, patched, and freed by:

- **@siddhu.v2**
- **@siddhu_irl**
- **@.klp_**
- **Official Discord Community:** [discord.gg/synthex](https://discord.gg/synthex)

---

## ⚠️ Disclaimer

This project is provided for **educational and reverse-engineering research purposes only**.  
Selfbots violate Discord's Terms of Service. Use responsibly.  
We take no responsibility for whatever you do with this software.
