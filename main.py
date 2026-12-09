from pathlib import Path

HOTFIX_SUBJECT: str = "Fix Friday deploy rollback loop; save checkout"


def main() -> None:
    Path("/output").mkdir(parents=True, exist_ok=True)
    Path("/output/entry.txt").write_text(
        HOTFIX_SUBJECT,
        encoding="utf-8",
    )


if __name__ == "__main__":
    main()
