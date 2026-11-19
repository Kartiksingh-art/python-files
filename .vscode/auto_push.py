from datetime import datetime
from pathlib import Path
import fcntl
import subprocess


ROOT = Path(__file__).resolve().parents[1]


def git(*args: str, check: bool = True) -> subprocess.CompletedProcess[str]:
    return subprocess.run(
        ["git", "-C", str(ROOT), *args],
        check=check,
        text=True,
    )


def main() -> None:
    lock_path = ROOT / ".git" / "auto-push.lock"
    with lock_path.open("w") as lock:
        fcntl.flock(lock, fcntl.LOCK_EX)

        git("add", "--all")
        changes = git("diff", "--cached", "--quiet", check=False)
        if changes.returncode not in (0, 1):
            raise subprocess.CalledProcessError(changes.returncode, changes.args)

        if changes.returncode == 1:
            timestamp = datetime.now().astimezone().strftime("%Y-%m-%d %H:%M:%S %Z")
            git("commit", "-m", f"Auto-save: {timestamp}")

        git("push")


if __name__ == "__main__":
    main()
