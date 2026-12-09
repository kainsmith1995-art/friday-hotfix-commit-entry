from pathlib import Path


def main() -> None:
    Path("/output").mkdir(parents=True, exist_ok=True)
    Path("/output/entry.txt").write_text(
        "Fix Friday deploy rollback loop; save checkout",
        encoding="utf-8",
    )


if __name__ == "__main__":
    main()
