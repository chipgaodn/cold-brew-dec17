import os

ENTRY = (
    "120g coarse coffee, sea-salt grind, +960g cold water (1:8) in jar. "
    "Stir 10s; steep 14h at 20C. Rinse paper, strain, never squeeze: "
    "bitter fines stay behind. Dilute 1:2 over ice."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 180, len(ENTRY)
    assert ENTRY.strip() == ENTRY
    out_dir = "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
    except OSError:
        out_dir = "output"
        os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
