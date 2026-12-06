from pathlib import Path


def build_entry():
    amounts = [38, 27, 19, 16]
    assert sum(amounts) == 100
    parts = [
        "I would spend $38 on a train ticket to the coast,",
        "$27 on a diner meal I do not have to cook,",
        "$19 on film for a camera that still works,",
        "and $16 on a cheap motel shower,",
        "because after six years of saving for emergencies,",
        "I would finally like to be the emergency that got handled.",
    ]
    return " ".join(parts)


def write_entry():
    text = build_entry()
    primary = Path("/output/entry.txt")
    try:
        primary.parent.mkdir(parents=True, exist_ok=True)
        primary.write_text(text + "\n", encoding="utf-8")
    except OSError:
        fallback = Path("output/entry.txt")
        fallback.parent.mkdir(parents=True, exist_ok=True)
        fallback.write_text(text + "\n", encoding="utf-8")


if __name__ == "__main__":
    write_entry()
