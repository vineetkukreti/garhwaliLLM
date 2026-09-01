#!/usr/bin/env python3
"""Start the translator UI/API and the annotation server for local development.

Bound to Ctrl+Shift+B via .vscode/tasks.json.

Ports are chosen at run time: each service asks for its preferred port and, if
something already holds it, takes the next free one. Nothing is killed and no
existing process is disturbed -- we move, not them.

    python scripts/dev_up.py                # both services, open a browser
    python scripts/dev_up.py --no-browser
    python scripts/dev_up.py --only translator
    python scripts/dev_up.py --port 9000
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
DEFAULT_MODEL_DIR = ROOT / "mt5_garhwali_fine_tuned"

RESET, DIM, BOLD = "\033[0m", "\033[2m", "\033[1m"
CYAN, GREEN, YELLOW, RED = "\033[36m", "\033[32m", "\033[33m", "\033[31m"


def port_is_free(port: int, host: str = "127.0.0.1") -> bool:
    """True if nothing is listening on `port`.

    SO_REUSEADDR is deliberately NOT set: we want a bind to fail while another
    process holds the port, which is exactly the condition we are probing for.
    """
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


def wait_until_up(url: str, timeout: float = 90.0) -> bool:
    deadline = time.time() + timeout
    while time.time() < deadline:
        try:
            with urllib.request.urlopen(url, timeout=2):
                return True
        except (urllib.error.URLError, OSError):
            time.sleep(0.4)
    return False


def pump(stream, tag: str, colour: str) -> None:
    """Forward a child's output with a service tag so the two are separable."""
    for raw in iter(stream.readline, b""):
        line = raw.decode("utf-8", "replace").rstrip()
        if line:
            print(f"{colour}[{tag}]{RESET} {line}", flush=True)


def launch(tag: str, colour: str, module: str, port: int, host: str, env: dict) -> subprocess.Popen:
    cmd = [sys.executable, "-m", "uvicorn", module,
           "--host", host, "--port", str(port), "--reload"]
    proc = subprocess.Popen(
        cmd, cwd=ROOT, env=env, stdout=subprocess.PIPE, stderr=subprocess.STDOUT
    )
    threading.Thread(target=pump, args=(proc.stdout, tag, colour), daemon=True).start()
    return proc


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__,
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--port", type=int, default=8000, help="preferred translator port")
    ap.add_argument("--annotate-port", type=int, default=8001)
    ap.add_argument("--host", default="127.0.0.1",
                    help="use 0.0.0.0 to expose on the LAN (mic needs localhost or https)")
    ap.add_argument("--only", choices=("translator", "annotate", "both"), default="both")
    ap.add_argument("--no-browser", action="store_true")
    ap.add_argument("--model-path", default=None)
    args = ap.parse_args()

    env = os.environ.copy()
    env["PYTHONPATH"] = f"src{os.pathsep}{env.get('PYTHONPATH', '')}".rstrip(os.pathsep)
    env.setdefault("PYTHONUNBUFFERED", "1")

    model_path = args.model_path or env.get("GARHWALI_MODEL_PATH")
    if not model_path and DEFAULT_MODEL_DIR.is_dir():
        model_path = str(DEFAULT_MODEL_DIR)
    if model_path:
        env["GARHWALI_MODEL_PATH"] = model_path

    print(f"\n{BOLD}Garhwali MT — dev servers{RESET}")
    print(f"{DIM}{'─' * 58}{RESET}")
    if model_path:
        print(f"  model      {model_path}")
    else:
        print(f"  {YELLOW}model      not set — /v1/translate will return 503{RESET}")
        print(f"  {DIM}           pass --model-path, or set GARHWALI_MODEL_PATH{RESET}")

    procs: list[tuple[str, subprocess.Popen]] = []
    claimed: set[int] = set()
    translator_url = None
    translator_docs_url = None
    annotate_url = None

    try:
        if args.only in ("translator", "both"):
            port = pick_port(args.port, claimed)
            claimed.add(port)
            if port != args.port:
                print(f"  {YELLOW}port {args.port} busy → translator moved to {port}{RESET}")
            translator_url = f"http://{args.host}:{port}/"
            translator_docs_url = f"http://{args.host}:{port}/docs"
            print(f"  {GREEN}translator {translator_url}{RESET}  {DIM}(UI + API){RESET}")
            print(f"  {DIM}api docs   {translator_docs_url}{RESET}")
            procs.append(("translator", launch("translator", CYAN, "app.main:app",
                                               port, args.host, env)))

        if args.only in ("annotate", "both"):
            port = pick_port(args.annotate_port, claimed)
            claimed.add(port)
            if port != args.annotate_port:
                print(f"  {YELLOW}port {args.annotate_port} busy → annotate moved to {port}{RESET}")
            annotate_url = f"http://{args.host}:{port}/"
            print(f"  {GREEN}annotate   {annotate_url}{RESET}")
            procs.append(("annotate", launch("annotate", YELLOW, "app.annotate:app",
                                             port, args.host, env)))

        print(f"{DIM}{'─' * 58}{RESET}")
        print(f"{DIM}Ctrl+C stops everything.{RESET}\n")

        if translator_url:
            health_probe = translator_url.rstrip("/") + "/health"
            ready_probe = translator_url.rstrip("/") + "/ready"
            print(f"{DIM}waiting for the model to load…{RESET}")
            if wait_until_up(ready_probe):
                print(f"{GREEN}✓ translator ready{RESET}  {translator_url}\n")
                if not args.no_browser:
                    webbrowser.open(translator_url)
                    if translator_docs_url:
                        webbrowser.open(translator_docs_url)
            else:
                if wait_until_up(health_probe, timeout=2):
                    print(f"{YELLOW}! translator UI is up, but the model is not ready{RESET}  {translator_url}\n")
                    if not args.no_browser:
                        webbrowser.open(translator_url)
                        if translator_docs_url:
                            webbrowser.open(translator_docs_url)
                else:
                    print(f"{RED}✗ translator did not come up — see the log above{RESET}\n")
        elif annotate_url and not args.no_browser:
            webbrowser.open(annotate_url)

        # Exit as soon as any child dies, so a crash is not silently ignored.
        while True:
            for name, proc in procs:
                code = proc.poll()
                if code is not None:
                    print(f"\n{RED}{name} exited with code {code}{RESET}")
                    return code or 1
            time.sleep(0.5)

    except KeyboardInterrupt:
        print(f"\n{DIM}stopping…{RESET}")
        return 0
    finally:
        for _, proc in procs:
            if proc.poll() is None:
                proc.send_signal(signal.SIGINT)
        deadline = time.time() + 8
        for _, proc in procs:
            try:
                proc.wait(timeout=max(0.1, deadline - time.time()))
            except subprocess.TimeoutExpired:
                proc.kill()


if __name__ == "__main__":
    raise SystemExit(main())
