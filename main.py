import os

ENTRY = "We deploy on Fridays because Monday-me deserves to inherit a mystery, not a plan."

assert len(ENTRY) <= 140, len(ENTRY)
assert "\n" not in ENTRY

def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
