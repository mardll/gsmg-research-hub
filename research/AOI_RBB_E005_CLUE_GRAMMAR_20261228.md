# E005 — RBB clue-grammar reconstruction
Date: 2026-12-28
Source: ci/base_chapter_lf.txt (273 normalized paragraphs)

## Directly encoded clue chain

The chapter itself gives a sequence of instructions, not merely a thematic hint:

- ¶228 identifies I, T, A, S, M as the first letters of paragraphs in the embedded Finney post.
- ¶229 says four paragraphs are exceptions: F, F, W, W.
- ¶230 says to inspect those four paragraphs, with an I-paragraph between them.
- ¶236 explicitly says to take the last letter of each of those four paragraphs because the “recognize the signs” instruction is at the end of the preceding paragraph.
- ¶237 gives STNM.
- ¶238-240 combine that with a nearby I and point to the “I STNM” / “Nm ST” genesis signature.
- ¶241 says FF and WW also carry a dedication meaning; WW = UUUU = “four U, for you”; FF is left as an exercise.
- ¶242-246 restate the first four and last four words of the hinting paragraph: “Today, Satoshi's true identity” and “I recognize the signs.” The author changes true to real in ¶243 and explicitly interprets the fragments as “Today, I” and “Satoshi's real identity, recognize the signs (at the end of the relevant paragraphs).”

This is strong support that “recognize the signs” is an instruction to read paragraph-final letters of a clue-selected set. It is not evidence that every F/F/W/W sequence in the entire RBB chapter must be mutated in the same way.

## Repeated structural observations in the current chapter

There are three authored, contiguous FFWW groups. Each has paragraph-final letters STNM:

| Group | Paragraphs | Paragraph initials | Paragraph-final letters |
|---|---:|---|---|
| Second Coming | 5-8 | FFWW | STNM |
| Purpose of Grycoin | 93-96 | FFWW | STNM |
| My Identity | 168-171 | FFWW | STNM |

The embedded Finney quote in ¶231-235 is FFWIW (one I paragraph between the last two W paragraphs). Its four F/F/W/W members end STNM; the I paragraph ends G.

The fact that the same FFWW/STNM motif occurs in multiple authored sections makes the signature a recurring structural marker, not a unique selector. Selecting one group by guess would introduce an arbitrary choice. The prior community retrace reports that the three quads and several subsets have already been tested negatively; do not re-run those exact sets.

## Word-boundary comparison across the three authored groups

| Group | ¶ | First four words | Last four words | Initial / final |
|---|---:|---|---|---|
| Second Coming | 5 | First thing I check | to use my keys | F / s |
|  | 6 | For those who don't | I created from that | F / t |
|  | 7 | When I wake up | to be alive again | W / n |
|  | 8 | When I died they | course I believed them | W / m |
| Purpose of Grycoin | 93 | For starters define the | define the project's purposes | F / s |
|  | 94 | Fairly simple This is | for the carbon budget | F / t |
|  | 95 | When defining this purpose | grycoins to CO2 emission | W / n |
|  | 96 | When setting those parity | approximately correct between them | W / m |
| My Identity | 168 | For those who don't | elegant solution for this | F / s |
|  | 169 | Face it I am | makes sense to object | F / t |
|  | 170 | While it may be | the case of Dorian | W / n |
|  | 171 | While it may be | protected you need them | W / m |

The three groups share the F/F/W/W and STNM signature but their surrounding words differ. A case-selection hypothesis must explain why one group or subset is relevant without arbitrary post-hoc selection.

## Hypothesis status

- **Confirmed:** the embedded Finney explanation defines a paragraph-end reading operation for the four exception paragraphs in the source post.
- **Observed:** the current chapter intentionally repeats three authored FFWW/STNM structures.
- **Not established:** which authored group, if any, is the RBB target selector; whether the marks apply to paragraph starts, ends, sentence ends, or interior word positions in Stage Two; whether an additional metadata or derivation twist remains.
- **Not established:** whether current chapter bytes are the exact July 30, 2019 input.

## Decision

Do not launch another hash sweep from this observation alone. First build a low-complexity selector grammar that distinguishes the repeated groups based on an explicit textual rule, and compare it to all previously tested sets. If no unique selector follows from the text, the next track should remain historical-source forensics rather than trying more arbitrary subsets.
