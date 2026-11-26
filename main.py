# SPDX-License-Identifier: MIT
"""One-Liner Laughs entry.

Writes exactly one funny line, 93 characters, well under the 200 character
limit, to the output target. Deterministic: no randomness, no input, no
network, same output every run.
"""

import os
import sys

JOKE = "I asked AI to write my wedding vows and it said it cannot commit to that relationship either."

DEFAULT_PATH = "/output/entry.txt"


def resolve_output_path(argv, env) -> str:
    """Return the output path: argv first, then $OUTPUT_PATH, then default."""
    if argv:
        return argv[0]
    from_env = env.get("OUTPUT_PATH")
    if from_env:
        return from_env
    return DEFAULT_PATH


def write_entry(path: str, text: str) -> None:
    """Write the joke to path, creating parent directories as needed."""
    parent = os.path.dirname(path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)


def main() -> None:
    path = resolve_output_path(sys.argv[1:], os.environ)
    write_entry(path, JOKE)
    print(JOKE)


if __name__ == "__main__":
    main()
