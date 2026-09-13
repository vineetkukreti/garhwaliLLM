#!/usr/bin/env python3
"""Deploy the Gradio translator demo to Hugging Face Spaces."""

import os
import sys
from pathlib import Path
from dotenv import load_dotenv
from huggingface_hub import HfApi

SPACE_NAME = "garhwali-hindi-translator"

def deploy():
    load_dotenv()
    token = os.environ.get("HF_TOKEN")
    if not token:
        print("[Error] HF_TOKEN not found in environment or .env file.")
        sys.exit(1)

    api = HfApi(token=token)
    user = api.whoami()["name"]
    repo_id = f"{user}/{SPACE_NAME}"
    space_dir = Path(__file__).parent.resolve()

    print(f"[Deploy] Authenticated as '{user}'.")
    print(f"[Deploy] Target Space: {repo_id}")

    # 1. Create Space repo if not exists
    print(f"[Deploy] Ensuring Space repository exists...")
    repo_url = api.create_repo(
        repo_id=repo_id,
        repo_type="space",
        space_sdk="gradio",
        exist_ok=True,
        private=False,
    )
    print(f"[Deploy] Space repository ready at: {repo_url}")

    # 2. Add HF_TOKEN as secret so Space can read private v4 model
    print(f"[Deploy] Injecting HF_TOKEN into Space secrets...")
    try:
        api.add_space_secret(
            repo_id=repo_id,
            key="HF_TOKEN",
            value=token,
            description="Token to read private v4 production model weights",
        )
        print("[Deploy] Secret HF_TOKEN registered successfully.")
    except Exception as exc:
        print(f"[Warning] Could not set space secret automatically: {exc}")
        print("          If model fails to load, please add HF_TOKEN under Space Settings -> Variables and Secrets.")

    # 3. Upload app files
    print(f"[Deploy] Uploading Space files from {space_dir}...")
    api.upload_folder(
        folder_path=str(space_dir),
        repo_id=repo_id,
        repo_type="space",
        ignore_patterns=["deploy.py", "__pycache__", "*.pyc", ".git*"],
        commit_message="Deploy Kafal AI Garhwali ↔ Hindi Neural MT v4 Gradio Space",
    )
    print("\n" + "=" * 60)
    print(f"🎉 SUCCESS! Space deployed and building.")
    print(f"🔗 Live Space URL: https://huggingface.co/spaces/{repo_id}")
    print("=" * 60)

if __name__ == "__main__":
    deploy()
