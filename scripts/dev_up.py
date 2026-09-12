#!/usr/bin/env python3
"""Start the Unified Platform: Frontend (Vite) and Backend API (FastAPI) for local development.

Bound to Ctrl+Shift+B via .vscode/tasks.json and .zed/tasks.json.

Strict Port Policy:
- Backend runs strictly on port 8000.
- Frontend runs strictly on port 5173.
- If ANY process holds either port, dev_up automatically detects and terminates
  that process before starting the services to ensure a clean, deterministic launch.
- MongoDB on port 27017 is preserved and verified (auto-started if offline).

Usage:
    python scripts/dev_up.py                # clean ports, start both services, open browser
    python scripts/dev_up.py --no-browser   # start both services without opening browser
    python scripts/dev_up.py --only backend # start backend only (auto-frees port 8000)
    python scripts/dev_up.py --only frontend# start frontend only (auto-frees port 5173)
    python scripts/dev_up.py --kill-only    # only kill conflicting processes on dev ports
"""

from __future__ import annotations

import argparse
import os
import signal
import socket
import subprocess
import sys
import threading
import time
import urllib.error
import urllib.request
import webbrowser
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CANDIDATE_MODEL_DIRS = [
    ROOT / "artifacts" / "outputs" / "mt5-small-v4-production" / "best",
    ROOT / "artifacts" / "outputs" / "mt5-small-v3-gold-expansion" / "best",
    ROOT / "artifacts" / "models" / "v2" / "best",
    ROOT / "artifacts" / "models" / "v1",
    ROOT / "mt5_garhwali_fine_tuned",
]

RESET, DIM, BOLD = "\033[0m", "\033[2m", "\033[1m"
CYAN, GREEN, YELLOW, RED, MAGENTA = "\033[36m", "\033[32m", "\033[33m", "\033[31m", "\033[35m"


def port_is_free(port: int, host: str = "127.0.0.1") -> bool:
    """True if nothing is listening on `port` on both IPv4 and IPv6."""
    try:
        for res in socket.getaddrinfo(host, port, socket.AF_UNSPEC, socket.SOCK_STREAM):
            af, socktype, proto, _, sa = res
            try:
                with socket.socket(af, socktype, proto) as sock:
                    sock.settimeout(0.3)
                    sock.connect(sa)
                    return False
            except OSError:
                pass
    except OSError:
        pass

    for check_host in ("127.0.0.1", "::1"):
        try:
            af = socket.AF_INET6 if ":" in check_host else socket.AF_INET
            with socket.socket(af, socket.SOCK_STREAM) as sock:
                sock.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
                sock.bind((check_host, port))
        except OSError:
            return False

    return True


def get_process_cmdline(pid: int) -> str:
    """Return a short human-readable description of what `pid` is executing."""
    try:
        cmdline_path = Path(f"/proc/{pid}/cmdline")
        if cmdline_path.exists():
            content = cmdline_path.read_bytes().replace(b"\x00", b" ").decode("utf-8", "replace").strip()
            if content:
                return content[:75]
        comm_path = Path(f"/proc/{pid}/comm")
        if comm_path.exists():
            return comm_path.read_text(encoding="utf-8").strip()
    except Exception:
        pass
    return "unknown"


def get_listener_pids(port: int) -> set[int]:
    """Find all PIDs listening on the specified TCP port."""
    pids: set[int] = set()
    my_pid = os.getpid()

    # 1. lsof -t -sTCP:LISTEN -i :{port}
    try:
        res = subprocess.run(
            ["lsof", "-t", "-sTCP:LISTEN", "-i", f":{port}"],
            capture_output=True,
            text=True,
            timeout=3,
        )
        if res.returncode == 0:
            for line in res.stdout.strip().splitlines():
                line = line.strip()
                if line.isdigit():
                    pid = int(line)
                    if pid != my_pid:
                        pids.add(pid)
    except Exception:
        pass

    # 2. ss -lptn 'sport = :{port}'
    try:
        res = subprocess.run(
            ["ss", "-lptn", f"sport = :{port}"],
            capture_output=True,
            text=True,
            timeout=3,
        )
        if res.returncode == 0:
            import re
            for m in re.finditer(r"pid=(\d+)", res.stdout):
                pid = int(m.group(1))
                if pid != my_pid:
                    pids.add(pid)
    except Exception:
        pass

    # 3. fuser {port}/tcp
    try:
        res = subprocess.run(
            ["fuser", f"{port}/tcp"],
            capture_output=True,
            text=True,
            timeout=3,
        )
        out = (res.stdout + " " + res.stderr).strip()
        if ":" in out:
            out = out.split(":", 1)[1]
        for token in out.split():
            clean = "".join(c for c in token if c.isdigit())
            if clean:
                pid = int(clean)
                if pid != my_pid:
                    pids.add(pid)
    except Exception:
        pass

    return pids


def kill_port(port: int, label: str = "") -> int:
    """Kill any process holding the specified port. Never kills port 27017 (MongoDB)."""
    if port == 27017:
        print(f"  {YELLOW}Protected port {port} (MongoDB) — skipping kill.{RESET}")
        return 0

    pids = get_listener_pids(port)
    if not pids:
        return 0

    lbl_str = f" [{label}]" if label else ""
    for pid in sorted(pids):
        desc = get_process_cmdline(pid)
        print(f"  {YELLOW}⚡ Detected conflicting process on port {port}{lbl_str}: PID {pid} ({desc}){RESET}")
        print(f"  {RED}✖ Sending SIGTERM to PID {pid}...{RESET}")
        try:
            os.kill(pid, signal.SIGTERM)
        except ProcessLookupError:
            pass
        except PermissionError:
            try:
                subprocess.run(["fuser", "-k", "-TERM", f"{port}/tcp"], capture_output=True)
            except Exception:
                pass

    deadline = time.time() + 1.5
    while time.time() < deadline:
        if port_is_free(port):
            print(f"  {GREEN}✓ Port {port} freed successfully.{RESET}")
            return len(pids)
        time.sleep(0.1)

    remaining = get_listener_pids(port)
    for pid in sorted(remaining):
        print(f"  {RED}⚠ PID {pid} still active. Sending SIGKILL...{RESET}")
        try:
            os.kill(pid, signal.SIGKILL)
        except ProcessLookupError:
            pass
        except PermissionError:
            try:
                subprocess.run(["fuser", "-k", "-KILL", f"{port}/tcp"], capture_output=True)
            except Exception:
                pass

    deadline = time.time() + 1.0
    while time.time() < deadline:
        if port_is_free(port):
            print(f"  {GREEN}✓ Port {port} freed after SIGKILL.{RESET}")
            return len(pids)
        time.sleep(0.1)

    if not port_is_free(port):
        print(f"  {RED}⚠ Warning: Port {port} could not be fully cleared!{RESET}")
    return len(pids)


def kill_other_dev_up_instances() -> None:
    """Terminate other running instances of dev_up.py to prevent process fights."""
    my_pid = os.getpid()
    try:
        res = subprocess.run(["pgrep", "-f", "scripts/dev_up.py"], capture_output=True, text=True)
        if res.returncode == 0:
            for line in res.stdout.strip().splitlines():
                if line.strip().isdigit():
                    pid = int(line.strip())
                    if pid != my_pid:
                        try:
                            cmdline = Path(f"/proc/{pid}/cmdline").read_bytes()
                            if b"dev_up.py" in cmdline:
                                print(f"  {YELLOW}⚡ Stopping previous dev_up instance (PID {pid})...{RESET}")
                                os.kill(pid, signal.SIGTERM)
                        except Exception:
                            pass
    except Exception:
        pass


def ensure_mongodb(host: str = "127.0.0.1", port: int = 27017) -> bool:
    """Ensure MongoDB is running on port 27017 without disturbing it."""
    try:
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as sock:
            sock.settimeout(0.5)
            sock.connect((host, port))
            print(f"  {GREEN}✓ MongoDB Database:{RESET}   mongodb://{host}:{port} {DIM}(Online & Ready){RESET}")
            return True
    except OSError:
        pass

    print(f"  {YELLOW}MongoDB is not running on port {port}. Attempting to start...{RESET}")
    try:
        res = subprocess.run(
            ["docker", "ps", "-a", "--filter", "name=mongodb_local", "--format", "{{.Names}}"],
            capture_output=True, text=True, timeout=3
        )
        if "mongodb_local" in res.stdout:
            print(f"  {CYAN}Starting Docker container mongodb_local...{RESET}")
            subprocess.run(["docker", "start", "mongodb_local"], check=True, capture_output=True)
            time.sleep(1.5)
            try:
                with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as sock:
                    sock.settimeout(1.0)
                    sock.connect((host, port))
                    print(f"  {GREEN}✓ MongoDB started via Docker.{RESET}")
                    return True
            except OSError:
                pass
    except Exception:
        pass

    try:
        subprocess.run(["systemctl", "start", "mongod"], capture_output=True, timeout=5)
        time.sleep(1.5)
        try:
            with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as sock:
                sock.settimeout(1.0)
                sock.connect((host, port))
                print(f"  {GREEN}✓ MongoDB started via systemctl.{RESET}")
                return True
        except OSError:
            pass
    except Exception:
        pass

    print(f"  {RED}⚠ MongoDB could not be reached on {host}:{port}. Backend data calls may fail.{RESET}")
    return False


def wait_until_up(url: str, timeout: float = 30.0) -> bool:
    deadline = time.time() + timeout
    while time.time() < deadline:
        try:
            with urllib.request.urlopen(url, timeout=2):
                return True
        except (urllib.error.URLError, OSError):
            time.sleep(0.3)
    return False


def pump(stream, tag: str, colour: str) -> None:
    """Forward a child's output with a service tag so logs are distinct and readable."""
    for raw in iter(stream.readline, b""):
        line = raw.decode("utf-8", "replace").rstrip()
        if line:
            print(f"{colour}[{tag}]{RESET} {line}", flush=True)


def launch(tag: str, colour: str, cmd: list[str], cwd: Path, env: dict) -> subprocess.Popen:
    """Launch process with process group isolation for clean signal propagation."""
    proc = subprocess.Popen(
        cmd,
        cwd=cwd,
        env=env,
        stdout=subprocess.PIPE,
        stderr=subprocess.STDOUT,
        start_new_session=True,
    )
    threading.Thread(target=pump, args=(proc.stdout, tag, colour), daemon=True).start()
    return proc


def main() -> int:
    ap = argparse.ArgumentParser(
        description=__doc__,
        formatter_class=argparse.RawDescriptionHelpFormatter
    )
    ap.add_argument("--port", type=int, default=8000, help="backend port (strictly 8000 by default)")
    ap.add_argument("--frontend-port", type=int, default=5173, help="frontend port (strictly 5173 by default)")
    ap.add_argument("--annotate-port", type=int, default=8001, help="legacy alias")
    ap.add_argument("--host", default="0.0.0.0", help="host to bind (default: 0.0.0.0)")
    ap.add_argument(
        "--only",
        choices=("backend", "frontend", "both", "translator", "annotate"),
        default="both",
        help="service to start (default: both)"
    )
    ap.add_argument("--no-browser", action="store_true", help="do not automatically open browser")
    ap.add_argument("--model-path", default=None, help="path to model directory")
    ap.add_argument("--kill-only", action="store_true", help="only terminate conflicting processes on ports and exit")
    args = ap.parse_args()

    if args.only == "translator":
        args.only = "backend"
    elif args.only == "annotate":
        args.only = "frontend"

    print(f"\n{BOLD}{CYAN}Garhwali MT — Unified Platform Dev Orchestrator{RESET}")
    print(f"{DIM}{'─' * 64}{RESET}")

    if args.kill_only:
        print(f"  {BOLD}Cleaning development ports...{RESET}")
        kill_port(args.port, "Backend")
        kill_port(args.frontend_port, "Frontend")
        kill_port(5174, "Alternate Frontend")
        kill_port(8011, "Legacy Backend")
        print(f"  {GREEN}✓ Port cleanup complete.{RESET}\n")
        return 0

    kill_other_dev_up_instances()

    print(f"  {BOLD}Port Conflict Resolution & Process Cleanup:{RESET}")
    if args.only in ("backend", "both"):
        kill_port(args.port, "Backend")
        kill_port(8011, "Legacy Backend")
    if args.only in ("frontend", "both"):
        kill_port(args.frontend_port, "Frontend")
        kill_port(5174, "Alternate Frontend")

    if args.only in ("backend", "both") and not port_is_free(args.port):
        print(f"  {RED}Error: Backend port {args.port} is still occupied. Aborting.{RESET}")
        return 1
    if args.only in ("frontend", "both") and not port_is_free(args.frontend_port):
        print(f"  {RED}Error: Frontend port {args.frontend_port} is still occupied. Aborting.{RESET}")
        return 1

    ensure_mongodb()

    env = os.environ.copy()
    env["PYTHONPATH"] = f"src{os.pathsep}backend{os.pathsep}{env.get('PYTHONPATH', '')}".rstrip(os.pathsep)
    env.setdefault("PYTHONUNBUFFERED", "1")

    env_file = ROOT / ".env"
    if env_file.exists():
        for line in env_file.read_text(encoding="utf-8").splitlines():
            line = line.strip()
            if line and not line.startswith("#") and "=" in line:
                k, v = line.split("=", 1)
                k, v = k.strip(), v.strip().strip('"').strip("'")
                if k:
                    env.setdefault(k, v)

    model_path = args.model_path or env.get("GARHWALI_MODEL_PATH")
    if not model_path:
        for candidate in CANDIDATE_MODEL_DIRS:
            if candidate.is_dir():
                model_path = str(candidate)
                break
    if model_path:
        env["GARHWALI_MODEL_PATH"] = model_path
        print(f"  {GREEN}✓ Model Checkpoint:{RESET} {model_path}")
    else:
        print(f"  {YELLOW}⚠ Model Checkpoint:{RESET} none found — neural translation will return 503")

    procs: list[tuple[str, subprocess.Popen]] = []
    backend_url = None
    frontend_url = None

    try:
        if args.only in ("backend", "both"):
            backend_url = f"http://127.0.0.1:{args.port}/"
            backend_docs_url = f"http://127.0.0.1:{args.port}/docs"
            print(f"  {CYAN}Backend API:{RESET}        {backend_url} {DIM}(Docs: {backend_docs_url}){RESET}")
            backend_cmd = [
                sys.executable, "-m", "uvicorn", "app.main:app",
                "--app-dir", "backend",
                "--host", args.host,
                "--port", str(args.port),
                "--reload"
            ]
            procs.append(("backend", launch("BACKEND", CYAN, backend_cmd, ROOT, env)))

        if args.only in ("frontend", "both"):
            frontend_url = f"http://localhost:{args.frontend_port}/"
            print(f"  {GREEN}Frontend Studio:{RESET}    {frontend_url}")
            frontend_cmd = [
                "npm", "run", "dev", "--",
                "--host", "0.0.0.0",
                "--port", str(args.frontend_port),
                "--strictPort"
            ]
            procs.append(("frontend", launch("FRONTEND", GREEN, frontend_cmd, ROOT / "frontend", env)))

        print(f"{DIM}{'─' * 64}{RESET}")
        print(f"{DIM}Initializing services and validating readiness…{RESET}\n")

        if backend_url:
            if wait_until_up(backend_url.rstrip("/") + "/health", timeout=30):
                print(f"  {GREEN}✓ Backend is healthy and serving API requests.{RESET}")
            else:
                print(f"  {YELLOW}⚠ Backend health check timed out. Checking process logs...{RESET}")

        if frontend_url:
            if wait_until_up(frontend_url, timeout=20):
                print(f"  {GREEN}✓ Frontend is ready and serving React studio.{RESET}")

        print(f"\n{BOLD}{GREEN}╔════════════════════════════════════════════════════════════════════════════╗{RESET}")
        print(f"{BOLD}{GREEN}║                   ✨  GARHWALI MT PLATFORM IS ONLINE  ✨                   ║{RESET}")
        print(f"{BOLD}{GREEN}╠════════════════════════════════════════════════════════════════════════════╣{RESET}")
        print(f"{BOLD}{GREEN}║{RESET}  🌐 Frontend Studio:   {BOLD}http://localhost:{args.frontend_port}{RESET}                              {BOLD}{GREEN}║{RESET}")
        print(f"{BOLD}{GREEN}║{RESET}  🚀 Backend API:       {BOLD}http://localhost:{args.port}{RESET}                                  {BOLD}{GREEN}║{RESET}")
        print(f"{BOLD}{GREEN}║{RESET}  📖 Interactive Docs:  {BOLD}http://localhost:{args.port}/docs{RESET}                             {BOLD}{GREEN}║{RESET}")
        print(f"{BOLD}{GREEN}║{RESET}  💾 MongoDB Database:  {BOLD}mongodb://127.0.0.1:27017{RESET}                            {BOLD}{GREEN}║{RESET}")
        if model_path:
            model_tag = Path(model_path).parent.name if "outputs" in model_path else Path(model_path).name
            print(f"{BOLD}{GREEN}║{RESET}  🧠 Active MT Model:   {CYAN}{model_tag[:38]:<38}{RESET}               {BOLD}{GREEN}║{RESET}")
        print(f"{BOLD}{GREEN}╚════════════════════════════════════════════════════════════════════════════╝{RESET}")
        print(f"\n{DIM}Press Ctrl+C to stop all servers.{RESET}\n")

        target_open = frontend_url if args.only in ("frontend", "both") else backend_url
        if target_open and not args.no_browser:
            try:
                webbrowser.open(target_open)
            except Exception:
                pass

        while True:
            for name, proc in procs:
                code = proc.poll()
                if code is not None:
                    print(f"\n{RED}Service '{name}' terminated with exit code {code}{RESET}")
                    return code or 1
            time.sleep(0.5)

    except KeyboardInterrupt:
        print(f"\n{DIM}Shutting down servers gracefully…{RESET}")
        return 0
    finally:
        for name, proc in procs:
            if proc.poll() is None:
                try:
                    os.killpg(os.getpgid(proc.pid), signal.SIGTERM)
                except Exception:
                    try:
                        proc.terminate()
                    except Exception:
                        pass
        deadline = time.time() + 2.5
        for name, proc in procs:
            try:
                proc.wait(timeout=max(0.1, deadline - time.time()))
            except subprocess.TimeoutExpired:
                try:
                    os.killpg(os.getpgid(proc.pid), signal.SIGKILL)
                except Exception:
                    proc.kill()

        if args.only in ("backend", "both"):
            kill_port(args.port)
        if args.only in ("frontend", "both"):
            kill_port(args.frontend_port)


if __name__ == "__main__":
    raise SystemExit(main())

