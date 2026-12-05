"""Entry for make.fun: A Poem for the Last Message You Never Sent.

Writes one poem about the last message never sent to
$MAKEFUN_OUTPUT_DIR/entry.txt. Standard library only, deterministic.
The poem is 254 characters: a 2 a.m. draft, a thumb that never sends,
and a number that changes before the words can leave.
"""

import os

POEM = (
    'At 2 a.m. I typed "I miss you" and watched the cursor blink.\n'
    "My thumb hovered over send like a held breath.\n"
    "I deleted it, typed it again, and left it sleeping in drafts\n"
    "for a year \u2014 until your number changed,\n"
    "and the words finally had nowhere left to go."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(POEM)


if __name__ == "__main__":
    main()
