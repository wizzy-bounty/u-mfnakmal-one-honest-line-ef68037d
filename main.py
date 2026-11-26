import os
from pathlib import Path


ENTRY = "Your prompts arrive as final decisions, then come back as rough drafts you swear were never final."


def main():
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8", newline="")


if __name__ == "__main__":
    main()
