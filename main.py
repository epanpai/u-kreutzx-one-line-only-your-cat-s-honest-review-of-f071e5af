#!/usr/bin/env python3
"""One Line Only: Your Cat's Honest Review of You — entry.

Writes exactly one cat review of its human to /output/entry.txt (1-120
UTF-8 characters, not only whitespace), as the sealed scorer's gate
requires. Deterministic, stdlib only, no network, no secrets, no
randomness.
"""

import os

ENTRY = "Food on time, laptop warm, lap acceptable — but he closes doors at 3am, so the zoomies now come with a written warning."

# Why this line: drafted against the judge's five criteria in order and
# program-counted against the field of 1,328 titles (see BUILD_LOG.md).
# (1) It is plainly a cat reviewing its human: the verdict is on the
# person's door policy, food service and laptop, not a joke about cats
# in general. (2) The twist is an escalation into bureaucracy: the cat
# answers closed doors with zoomies that now arrive with a written
# warning — the pet formally disciplining its owner. (3) One concrete
# detail does the work, the 3am zoomies, folded together with the warm
# laptop, the food service and the closed doors the brief names. (4) One
# tight sentence, 119 characters, setup folded into the punchline.
# (5) Fresh: no star-rating opener (129 "two stars" titles in the field),
# "written warning" appears in only 2 of 1,328 titles, and the
# cat-as-HR-manager angle is nowhere in it — no can opener, no empty
# bowl, no laptop-as-bed retread as the joke itself.


def main() -> None:
    text = ENTRY
    chars = len(text)
    encoded = text.encode("utf-8")
    # Gate self-check: 1-120 chars, UTF-8, single line, not whitespace-only.
    assert 1 <= chars <= 120, f"entry is {chars} chars, gate needs 1-120"
    assert text.strip() != "", "entry must not be whitespace-only"
    assert text == text.strip(), "entry must not start or end with whitespace"
    assert "\n" not in text and "\r" not in text, "entry must be one line"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    tmp_path = out_path + ".tmp"
    with open(tmp_path, "wb") as f:
        f.write(encoded)
    os.replace(tmp_path, out_path)
    # Verify the written bytes: exactly the entry, no trailing newline,
    # and decode back to the same text (guards against a bad write).
    with open(out_path, "rb") as f:
        written = f.read()
    assert written == encoded, "written bytes differ from entry"
    assert len(written) == len(encoded), "written byte count differs from entry"
    assert written.decode("utf-8") == text, "written text differs from entry"
    assert len(written.decode("utf-8")) == chars, "written char count differs"
    assert not written.endswith(b"\n"), "entry file must not end with a newline"
    print(f"entry: {text}")
    print(f"characters: {chars}")
    print(f"bytes: {len(encoded)}")
    print(f"wrote: {out_path}")


if __name__ == "__main__":
    main()
