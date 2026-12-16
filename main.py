import os

ENTRY = """1. Ladle 1 litre broth into a jug; keep it. Add 500ml hot water, stir, simmer 2 minutes, taste.
2. Add 400g rinsed canned beans or frozen peas and 200g small-diced potato; simmer 10 minutes until tender.
3. Still sharp? Swap 250ml broth for 250ml hot water; simmer 2 minutes, taste again.
4. Off heat, stir in 2 teaspoons lemon juice or vinegar and 1 tablespoon olive oil. Taste; add 1 teaspoon acid only if needed.
5. Serve over unsalted rice or plain bread. Freeze saved broth for later, diluted.
Why: dilution plus unsalted bulk cuts salt per spoon; acid and fat soften its bite, wasting nothing."""


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
