# SPDX-License-Identifier: MIT
"""Write the one-line late excuse entry."""

import os

EXCUSE = (
    "Sorry I'm late \u2014 I waved back at someone waving past me, "
    "so I took a three-block detour to outrun the embarrassment."
)


def output_dir():
    for name in ("MAKEFUN_OUTPUT_DIR", "OUTPUT_DIR"):
        value = os.environ.get(name)
        if value:
            return value
    return "/output"


def main():
    assert "\n" not in EXCUSE
    assert len(EXCUSE) <= 200
    folder = output_dir()
    os.makedirs(folder, exist_ok=True)
    path = os.path.join(folder, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(EXCUSE + "\n")
    print(EXCUSE)


if __name__ == "__main__":
    main()
