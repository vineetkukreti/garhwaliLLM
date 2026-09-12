import argparse
import sys
from pathlib import Path
import uvicorn

ROOT = Path(__file__).resolve().parent.parent
SRC_DIR = ROOT / "src"
BACKEND_DIR = ROOT / "backend"

for p in (str(SRC_DIR), str(BACKEND_DIR)):
    if p not in sys.path:
        sys.path.insert(0, p)

def main():
    parser = argparse.ArgumentParser(description="Run Garhwali MT Unified Backend Server")
    parser.add_argument("--host", default="0.0.0.0", help="Bind host (default: 0.0.0.0)")
    parser.add_argument("--port", type=int, default=8000, help="Bind port (default: 8000)")
    parser.add_argument("--reload", action="store_true", help="Enable auto-reload for development")
    args = parser.parse_args()

    # If port is occupied, automatically free it
    try:
        from scripts.dev_up import kill_port
        kill_port(args.port, "Backend")
    except Exception:
        pass

    print(f"🚀 Starting Garhwali MT Unified Backend on http://{args.host}:{args.port}")
    uvicorn.run("app.main:app", host=args.host, port=args.port, reload=args.reload, app_dir=str(BACKEND_DIR))

if __name__ == "__main__":
    main()
