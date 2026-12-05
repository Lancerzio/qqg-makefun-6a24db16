from pathlib import Path


OUTPUT_PATH = Path("/output/entry.txt")


def main() -> None:
    apology = (
        "Sorry I said checkout was fixed. "
        "I fixed the typo in ‘paymant declined’ and told you the red alert was gone."
    )
    OUTPUT_PATH.write_bytes(apology.encode("utf-8"))


if __name__ == "__main__":
    main()
