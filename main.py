from pathlib import Path

LAST_WISHES = "3%: tell my charger I loved her, delete the 4,000 screenshots,"
MAPS_WARNING = "and if anyone opens Maps now, we both die in this parking garage."
OUTPUT_PATH = Path("/output/entry.txt")


def build_entry() -> str:
    return " ".join((LAST_WISHES, MAPS_WARNING))


def main() -> None:
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_bytes(build_entry().encode("utf-8"))


if __name__ == "__main__":
    main()
