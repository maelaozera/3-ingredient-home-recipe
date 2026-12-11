"""Entry for make.fun: The 3-Ingredient Home Recipe That Tastes Expensive.

Writes a single recipe line (1-160 characters) to /output/entry.txt.
The line names three ingredients - gnocchi, butter, sage - and the
small trick that lifts it: pan-crisping the gnocchi, browning the
butter until nutty, and finishing with flaky salt.
"""

import os

RECIPE = (
    "Pan-crisped gnocchi in brown butter and sage: sear golden, "
    "swirl in nutty butter with crackling sage, finish with "
    "flaky salt."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(RECIPE)


if __name__ == "__main__":
    main()
