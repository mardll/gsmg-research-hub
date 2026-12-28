# Aoi RBB — segmentation calibration and first hypothesis results
Date: 2026-12-28
Branch: aoi-rbb-strategy-shift-20261228

## Decision taken

Do not launch another RBB brute-force run. First establish a boundary model that explains both the certified Stage One vector and the author's Grycoin Block 2 worked example. Treat paragraph boundaries, sentence boundaries, and visual line wrapping as distinct structures.

## Experiment E001 — Grycoin Block 2 base bytes

**Status: PASS**

Source: Aoi's original Reddit post, Grycoin Block 2, Question section. The post says to start at the first I, stop at the period after method, and omit surrounding spaces/line breaks. It also says the unchanged text hash starts with 7759227; the solver's copy-paste representation used LF line breaks.

Reconstructed exact calibration:
- UTF-8 byte length: 1,549.
- Paragraphs: 10.
- Paragraph separators: LF-LF (two LF bytes).
- Sentence continuations inside paragraphs are spaces, not additional line breaks.
- MD5 under LF-LF: 7759227d7406d8230d7e3a8f7b9846d7 — exact match.
- MD5 after replacing paragraph separators with CRLF-CRLF: e997007971f6f17c8775d83f30edb4c6 — distinct serialization.

The two sentence continuations that must remain spaces include:
- ...outing himself. Even after I explained...
- ...where you recognize the signs. And keep the rest...

This resolves why an earlier manually reconstructed variant failed: it had introduced single LF bytes at these two positions. The corrected fixture is in tools/aoi_rbb/block2_base_preflight.py.

## Experiment E002 — Are the two displayed edits the full answer?

**Status: FAIL as a complete-answer hypothesis; PASS as a local illustration.**

Apply only the two specific edits described in the post:
- paragraph 5 opening I -> i;
- the f in the first sentence's himself. -> F.

Results:
- MD5 with LF-LF paragraph separators: 98966fafe2e086f826881faaf01f5662.
- MD5 with CRLF-CRLF paragraph separators: b668273ec1a1c96201c8649d7233f839.

Neither begins with the published marked-answer prefix 3c6. These are therefore examples of the kind of case change, not a complete marked candidate.

The example also demonstrates why boundary types must not be collapsed: himself ends the first sentence of paragraph 5, but it is not the final word of that paragraph (the paragraph continues with Even after I explained...). The displayed transform is sentence-internal at paragraph level.

## Experiment E003 — Current chapter signature inventory

**Status: PASS for structural observation; INCONCLUSIVE for the extraction rule.**

Using ci/base_chapter_lf.txt on this branch:
- 273 normalized paragraphs.
- Three unbroken FFWW runs with final alphabetic letters STNM:
  - paragraphs 5–8, under 1. Second Coming;
  - paragraphs 93–96, under 1. Purpose of Grycoin;
  - paragraphs 168–171, under 1. My Identity.
- The embedded Hal Finney quotation at paragraphs 231–235 is FFWIW, with end letters STNGM; removing the intervening I-paragraph yields the familiar STNM from the four F/F/W/W paragraphs.
- Thus the three authored runs are contiguous, while the reprinted source passage retains its I interruption. This is a reproducible structural feature, not by itself a candidate transformation rule.

A normalization caveat: this file is already a plain LF-normalized text view. Counts of literal br tags or trailing whitespace in it are not counts in the original Wattpad HTML. Keep raw HTML, rendered-copy, and normalized-text statistics in separate ledgers.

## What these experiments teach us

1. A correct model must preserve at least three layers: paragraph starts, sentence ends, and paragraph ends.
2. Aoi's Block 2 example does not support a naive rule that every raised letter must be the last letter of the paragraph.
3. The Stage One result remains a separate certified vector: four F/F/W/W paragraphs receive first-letter downcase and paragraph-final-letter upcase. That is a calibration, not permission to force every later example into the same boundary rule.
4. The three unbroken RBB F/F/W/W runs and the interrupted Finney quotation should be used as training evidence for a selector/classifier. Do not simply flip those four groups again; community work has already tested those hand-picked candidate sets.
5. Historical July 2019 source bytes remain unresolved. A perfect selector over today's Wattpad copy may still hash the wrong source revision.

## Next experiment selected

**E004 — Boundary grammar reconstruction, not a hash sweep.**

Build a small deterministic representation of every paragraph as:
- paragraph initial character;
- sentence spans and each sentence's first/last alphabetic character;
- paragraph final alphabetic character;
- first/last four words;
- preceding heading/section context.

Then compare the feature patterns of:
- the four known Stage One exception paragraphs;
- the two positions explicitly illustrated in Grycoin Block 2;
- the three authored RBB F/F/W/W runs;
- the interrupted embedded Finney quotation.

The experiment must produce a simple rule with falsifiable predictions. If no low-complexity rule explains all calibrations, retain competing models instead of arbitrarily widening the search space.

No conclusion about the live RBB address follows from E001–E003.
