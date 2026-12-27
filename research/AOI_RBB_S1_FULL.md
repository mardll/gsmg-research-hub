# Aoi RBB — corrected S1 paragraph-edge sweep

The S1 transform is the certified Stage-One paragraph-edge mechanic: for each selected paragraph, lowercase its first alphabetic character and uppercase its final alphabetic character. The prior version incorrectly uppercased the final alphabetic character of the first sentence; that version's run is retained only as a legacy, non-authoritative experiment.

The corrected implementation is in ci/rtl_ci.py. Its workflow preflight asserts both paragraph-edge changes on a sample paragraph, no suffix bytes, 273 source paragraphs, and the Stage-One and Block-76 calibration vectors.

The corrected run tests 2^25 masks, 20 non-overlapping shards, CRLFCRLF and LFLF joins, and BIP44 index 0. A negative result is valid only after all 20 shards complete with DONE lines and artifacts, with exact coverage and zero hits. If index 0 is negative, indices 1–5 require a separate full sweep.

Do not combine legacy run 52130007539 with corrected results.