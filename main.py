#!/usr/bin/env python3
"""One Packet, One Genius Upgrade - make.fun entry.

Writes one vivid sentence naming the single best real-world upgrade
that turns a packet of instant noodles into a restaurant-grade bowl.

The upgrade: simmer a Parmesan rind in the broth. A rind is the part
of the cheese a restaurant kitchen never throws away - it melts into
stock, giving body, salt and a nutty depth no seasoning sachet can fake.
"""

import os

SENTENCE = (
    "Simmer a 20 g Parmesan rind in the broth for ten minutes and the soup "
    "turns glossy, salty and nutty, coating every noodle like a restaurant stock."
)

MAX_CHARS = 180


def main() -> None:
    text = SENTENCE.strip()
    # Gate, asserted in the entry program: exactly one sentence,
    # 1 to 180 characters of UTF-8 text, not only white space.
    assert 1 <= len(text) <= MAX_CHARS, f"length {len(text)} outside 1..{MAX_CHARS}"
    assert text and not text.isspace(), "text must not be only white space"
    assert text.count(".") == 1 and text.endswith("."), "must be exactly one sentence"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    print(f"wrote {path}: {len(text)} characters")


if __name__ == "__main__":
    main()
