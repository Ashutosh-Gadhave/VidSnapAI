import os
import subprocess
import sys
import time
from pathlib import Path


ROOT = Path(__file__).resolve().parent


def main() -> None:
    print("Starting VidSnapAI...")
    web_process = subprocess.Popen(
        [sys.executable, "main.py"],
        cwd=str(ROOT),
        creationflags=subprocess.CREATE_NEW_CONSOLE if os.name == "nt" else 0,
    )
    queue_process = subprocess.Popen(
        [sys.executable, "generate_process.py"],
        cwd=str(ROOT),
        creationflags=subprocess.CREATE_NEW_CONSOLE if os.name == "nt" else 0,
    )

    try:
        while True:
            time.sleep(1)
    except KeyboardInterrupt:
        print("Stopping VidSnapAI...")
        web_process.terminate()
        queue_process.terminate()
        web_process.wait(timeout=5)
        queue_process.wait(timeout=5)


if __name__ == "__main__":
    main()
