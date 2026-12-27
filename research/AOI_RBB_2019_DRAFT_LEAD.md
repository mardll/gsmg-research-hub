# Aoi RBB — historical draft recovery lead (2026-12-27)

## Why this is now the highest-value non-computational lead

The public issue #39 in floflo777/open-crypto-puzzles records a specific request made on 2026-11-14 to Reddit user @bulleteyedk. The request says this user had mentioned saving a copy of Wattpad part 720888559 ("Second") around mid-April 2019, before the part's last modification on 2019-07-23T23:12:04Z. The request asks whether that byte-preserving copy still exists.

This is materially stronger than another speculative candidate family. The current Wattpad part was created 2019-04-17T23:06:03Z and modified 2019-07-23T23:12:04Z. The final 0.777 BTC escrow was funded after the last modification on 2019-07-30. The author's 2019-07-30 update says one twist was removed and the paragraph separator changed to CRLFCRLF. Therefore an April snapshot is a useful witness to the pre-edit text, but it is not automatically the exact July 30 hashed buffer; it could reveal what changed between April and July.

## Evidence chain

- Public issue: https://github.com/floflo777/open-crypto-puzzles/issues/39
- Specific 2026-11-14 request to @bulleteyedk: issue comment 20.
- Wattpad part: https://www.wattpad.com/720888559-second
- Part metadata: created 2019-04-17T23:06:03Z; modified 2019-07-23T23:12:04Z.
- Final funding/revision: 2019-07-30.
- Current chapter: paragraph text is certified against Wattpad per-paragraph IDs for 272/273 entries; the remaining duplicate "What?" ID is explained by Wattpad's duplicate-ID salt, not an edit.

## Next actions

1. Locate the original 2019 Reddit comment by @bulleteyedk that mentioned the saved copy.
2. Check whether the author/user or a public archive has preserved the April capture.
3. If recovered, preserve raw bytes and metadata before normalizing anything. Compare it paragraph-by-paragraph with current Wattpad text, including punctuation, capitalization, paragraph order, hard line breaks, NBSP, and trailing spaces.
4. Do not treat the April snapshot as the final answer. Determine which edits occurred before the July 23 save and which further change was introduced by the July 30 rehash.
5. Ask the owner for the raw artifact; do not ask for a retyped or reformatted copy if byte fidelity is available.

## Current compute status

The corrected S1 implementation now changes the first and final alphabetic character of each selected paragraph. The previous run 52130007539 used an incorrect first-sentence-end transform and must not be cited as authoritative. Corrected run 52133696429 has been created but is queued. Other bounded experiments remain queued behind the existing GitHub Actions load.
