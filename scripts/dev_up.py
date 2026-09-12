#!/usr/bin/env python3
"""Start the Unified Platform: Frontend (Vite) and Backend API (FastAPI) for local development.

Bound to Ctrl+Shift+B via .vscode/tasks.json and .zed/tasks.json.

Ports are chosen at run time: each service asks for its preferred port and, if
something already holds it, takes the next free one. Nothing is killed and no
existing process is disturbed -- we move, not them.

    python scripts/dev_up.py                # both services, open browser to main UI
    python scripts/dev_up.py --no-browser   # do not open browser
    python scripts/dev_up.py --only backend # backend only
    python scripts/dev_up.py --only frontend# frontend only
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
    ROOT / "outputs" / "mt5-small-v4-production" / "best",
    ROOT / "outputs" / "mt5-small-v3-gold-expansion" / "best",
    ROOT / "artifacts" / "models" / "v2" / "best",
    ROOT / "artifacts" / "models" / "v1",
    ROOT / "mt5_garhwali_fine_tuned",
]

RESET, DIM, BOLD = "\033[0m", "\033[2m", "\033[1m"
CYAN, GREEN, YELLOW, RED, MAGENTA = "\033[36m", "\033[32m", "\033[33m", "\033[31m", "\033[35m"


def port_is_free(port: int, host: str = "127.0.0.1") -> bool:
    """True if nothing is listening on `port`."""
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as sock:
        try:
            sock.bind((host, port))
        except OSError:
            return False
    return True


def pick_port(preferred: int, taken: set[int], *, limit: int = 60) -> int:
    """First free port at or above `preferred`, skipping ones we already claimed."""
    for candidate in range(preferred, preferred + limit):
        if candidate not in taken and port_is_free(candidate):
            return candidate
    raise RuntimeError(f"No free port in {preferred}..{preferred + limit}")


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
    """Forward a child's output with a service tag so the two are separable."""
    for raw in iter(stream.readline, b""):
        line = raw.decode("utf-8", "replace").rstrip()
        if line:
            print(f"{colour}[{tag}]{RESET} {line}", flush=True)


def launch(tag: str, colour: str, cmd: list[str], cwd: Path, env: dict) -> subprocess.Popen:
    proc = subprocess.Popen(
        cmd, cwd=cwd, env=env, stdout=subprocess.PIPE, stderr=subprocess.STDOUT
    )
    threading.Thread(target=pump, args=(proc.stdout, tag, colour), daemon=True).start()
    return proc


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__,
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--port", type=int, default=8000, help="preferred backend port (default: 8000)")
    ap.add_argument("--frontend-port", type=int, default=5173, help="preferred frontend port (default: 5173)")
    ap.add_argument("--annotate-port", type=int, default=8001, help="legacy alias for second port")
    ap.add_argument("--host", default="127.0.0.1",
                    help="use 0.0.0.0 to expose on the LAN (default: 127.0.0.1)")
    ap.add_argument("--only", choices=("backend", "frontend", "both", "translator", "annotate"),
                    default="both", help="service to start (default: both)")
    ap.add_argument("--no-browser", action="store_true", help="do not automatically open the browser")
    ap.add_argument("--model-path", default=None, help="path to model directory")
    args = ap.parse_args()

    # Map legacy choices
    if args.only == "translator":
        args.only = "backend"
    elif args.only == "annotate":
        args.only = "frontend"

    env = os.environ.copy()
    env["PYTHONPATH"] = f"src{os.pathsep}backend{os.pathsep}{env.get('PYTHONPATH', '')}".rstrip(os.pathsep)
    env.setdefault("PYTHONUNBUFFERED", "1")

    # Load .env if present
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

    print(f"\n{BOLD}Garhwali MT — Unified Platform Dev Servers{RESET}")
    print(f"{DIM}{'─' * 62}{RESET}")
    if model_path:
        print(f"  {BOLD}Model Checkpoint:{RESET} {model_path}")
    else:
        print(f"  {YELLOW}Model Checkpoint:{RESET} not loaded — /v1/translate will return 503")
        print(f"  {DIM}                 pass --model-path, or set GARHWALI_MODEL_PATH{RESET}")

    procs: list[tuple[str, subprocess.Popen]] = []
    claimed: set[int] = set()
    backend_url = None
    backend_docs_url = None
    frontend_url = None

    try:
        # 1. Launch Backend Server (FastAPI)
        if args.only in ("backend", "both"):
            b_port = pick_port(args.port, claimed)
            claimed.add(b_port)
            if b_port != args.port:
                print(f"  {YELLOW}port {args.port} busy → backend moved to {b_port}{RESET}")
            backend_url = f"http://{args.host}:{b_port}/"
            backend_docs_url = f"http://{args.host}:{b_port}/docs"
            print(f"  {CYAN}Backend API:{RESET}    {backend_url} {DIM}(Docs: {backend_docs_url}){RESET}")
            backend_cmd = [
                sys.executable, "-m", "uvicorn", "app.main:app",
                "--app-dir", "backend",
                "--host", args.host,
                "--port", str(b_port),
                "--reload"
            ]
            procs.append(("backend", launch("backend", CYAN, backend_cmd, ROOT, env)))

        # 2. Launch Frontend UI (Vite)
        if args.only in ("frontend", "both"):
            f_port = pick_port(args.frontend_port, claimed)
            claimed.add(f_port)
            if f_port != args.frontend_port:
                print(f"  {YELLOW}port {args.frontend_port} busy → frontend moved to {f_port}{RESET}")
            frontend_url = f"http://{args.host}:{f_port}/"
            print(f"  {GREEN}Frontend UI:{RESET}    {frontend_url} {DIM}(Unified React Studio){RESET}")
            frontend_cmd = [
                "npm", "run", "dev", "--",
                "--host", args.host,
                "--port", str(f_port)
            ]
            procs.append(("frontend", launch("frontend", GREEN, frontend_cmd, ROOT / "frontend", env)))

        print(f"{DIM}{'─' * 62}{RESET}")
        print(f"{DIM}Press Ctrl+C to stop all servers.{RESET}\n")

        # Wait for readiness and optionally open browser
        target_url = frontend_url or backend_url
        if target_url and not args.no_browser:
            print(f"{DIM}Waiting for servers to initialize…{RESET}")
            if backend_url:
                wait_until_up(backend_url.rstrip("/") + "/health", timeout=10)
            if frontend_url:
                wait_until_up(frontend_url, timeout=15)
            print(f"{GREEN}✓ Ready! Opening browser to {target_url}{RESET}\n")
            webbrowser.open(target_url)

        # Keep alive and monitor child processes
        while True:
            for name, proc in procs:
                code = proc.poll()
                if code is not None:
                    print(f"\n{RED}{name} exited with code {code}{RESET}")
                    return code or 1
            time.sleep(0.5)

    except KeyboardInterrupt:
        print(f"\n{DIM}Stopping servers…{RESET}")
        return 0
    finally:
        for _, proc in procs:
            if proc.poll() is None:
                proc.send_signal(signal.SIGINT)
        deadline = time.time() + 5
        for _, proc in procs:
            try:
                proc.wait(timeout=max(0.1, deadline - time.time()))
            except subprocess.TimeoutExpired:
                proc.kill()


if __name__ == "__main__":
    raise SystemExit(main())

