import subprocess, sys, os, signal

HERE = os.path.dirname(os.path.abspath(__file__))
MAIN = os.path.join(HERE, "main.py")

IN_WSL = sys.platform.startswith("linux")

env = dict(os.environ)
env.pop("PYTHONSTARTUP", None)
env.pop("PYTHONPATH", None)
env["PIP_BREAK_SYSTEM_PACKAGES"] = "1"
env["PIP_QUIET"] = "2"
env["PYTHONWARNINGS"] = "ignore"

if IN_WSL:
    python = sys.executable
    cmd = [python, "-W", "ignore", MAIN]
    stderr_target = open(os.devnull, "w")
else:
    def to_wsl(p):
        p = p.replace("\\", "/")
        if len(p) > 1 and p[1] == ":":
            drive = p[0].lower()
            p = f"/mnt/{drive}{p[2:]}"
        return p
    wsl_main = to_wsl(MAIN)
    cmd = ["wsl", "-d", "ubuntu", "--", "/usr/bin/python3.11", "-W", "ignore", wsl_main]
    stderr_target = open(os.devnull, "w")

try:
    proc = subprocess.Popen(
        cmd,
        stdout=sys.stdout,
        stderr=stderr_target,
        env=env,
    )
    proc.wait()
except KeyboardInterrupt:
    try: proc.send_signal(signal.SIGINT)
    except: pass
    proc.wait()
