#!/usr/bin/env python3
"""Byte-exact preflight for AoiNakamoto's Grycoin Block 2 worked example.

This is a calibration fixture, not a solver. It verifies the author's
published unmodified-text digest and records the explicitly illustrated
two case changes without claiming they are the complete marked answer.
"""

from __future__ import annotations

import hashlib
import json

BASE_TEXT = """I thought I would write a bit about the format for block 77, giving a simple example for that.

As is already clear from the reference to block 29, people are supposed to keep the whole long text and change only a couple of letters in their capitalization.

For example, if the letter "n" at the end of the last paragraph was part of the solution, you would be expected to change it to "N" and write "capitalizatioN".

For what it's worth, that "n" is not part of the solution, which is obvious to anyone able to recognize the signs.

I expected otherwise, but actually not many people do recognize the signs in Satoshi's Bitcointalk post outing himself. Even after I explained the method used and the result in detail.

On the other hand, if you were able to recognize the signs and thought that the "I" at the beginning of the previous paragraph was one of them, you would be expected to change that "I" as well to a "i".

When you do that, you would end up changing "I" to "i" and "himself" to "himselF".

Which would be the solution, once you do that for all the paragraphs where you recognize the signs. And keep the rest completely unchanged.

I think this easy example should be enough to completely clear up the remaining problems with finding the correct format for both stages of block 77. Should not take too long until someone sees the light now. At least for the first stage...

And it should be someone mining with the mind. While it may be possible to write a script for this, it should be faster to solve by the thinking only method."""

EXPECTED_LF_MD5 = "7759227d7406d8230d7e3a8f7b9846d7"
EXPECTED_CRLF_MD5 = "e997007971f6f17c8775d83f30edb4c6"
EXPECTED_DEMO_LF_MD5 = "98966fafe2e086f826881faaf01f5662"
EXPECTED_DEMO_CRLF_MD5 = "b668273ec1a1c96201c8649d7233f839"


def md5_hex(text: str) -> str:
    return hashlib.md5(text.encode("utf-8")).hexdigest()


def main() -> int:
    paragraphs = BASE_TEXT.split("\n\n")
    assert len(BASE_TEXT.encode("utf-8")) == 1549
    assert len(paragraphs) == 10

    actual_lf = md5_hex(BASE_TEXT)
    crlf_text = BASE_TEXT.replace("\n\n", "\r\n\r\n")
    actual_crlf = md5_hex(crlf_text)

    # Apply only the two concrete example changes described in the post:
    # paragraph 5's initial I -> i, and "himself." -> "himselF." in its
    # first sentence. This is not asserted to be the complete solution.
    demo = BASE_TEXT.replace("I expected otherwise", "i expected otherwise", 1)
    demo = demo.replace("himself.", "himselF.", 1)
    demo_crlf = demo.replace("\n\n", "\r\n\r\n")

    assert actual_lf == EXPECTED_LF_MD5, (actual_lf, EXPECTED_LF_MD5)
    assert actual_crlf == EXPECTED_CRLF_MD5, (actual_crlf, EXPECTED_CRLF_MD5)
    assert md5_hex(demo) == EXPECTED_DEMO_LF_MD5
    assert md5_hex(demo_crlf) == EXPECTED_DEMO_CRLF_MD5

    result = {
        "status": "PASS",
        "source_bytes_utf8": len(BASE_TEXT.encode("utf-8")),
        "paragraphs": len(paragraphs),
        "base_lf_lf_md5": actual_lf,
        "base_crlf_crlf_md5": actual_crlf,
        "two_example_flips_lf_lf_md5": md5_hex(demo),
        "two_example_flips_crlf_crlf_md5": md5_hex(demo_crlf),
        "interpretation": (
            "Byte/serialization calibration passes. The two illustrated flips "
            "are not the complete marked answer and must not be treated as such."
        ),
    }
    print(json.dumps(result, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
