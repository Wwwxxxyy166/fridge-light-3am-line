"""Entry for make.fun competition."""

ENTRY = "That is your sister's last dumpling, you are 'just checking it is still good,' and at breakfast you will blame the cat, who has an alibi and a lawyer."
MAX_CHARS = 160


def validate():
    if len(ENTRY) > MAX_CHARS:
        raise ValueError(f"Entry exceeds {MAX_CHARS} characters: {len(ENTRY)}")


def main():
    import os
    validate()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
