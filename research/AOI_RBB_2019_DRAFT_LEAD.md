# Aoi RBB — historical draft recovery lead (2026-12-27)

## Why this is now the highest-value non-computational lead

The public Reddit thread for the final block contains a direct exchange with @bulleteyedk. The latest accessible comment says they checked their old Quizchain archive and **do not have a July 2019 copy of part 720888559**. They do have a complete browser-saved copy of the Wattpad story “Second” from April 15, 2019, but that archive is story ID 184148284 and at that time its only part was 717956015 (“FU AOI”). It is therefore **not** an April snapshot of the target chapter 720888559.

The April archive may still be useful for understanding the original Wattpad reader HTML, app.js, desktop-web.css, paragraph markup, and browser copy/rendering behavior. Its author reports that data-p-id equals MD5 of actual paragraph text for all 25 paragraphs in the saved page, including one trailing-space case, and that the saved CSS has `pre { white-space: pre-wrap; }`. It cannot directly reveal the missing July chapter bytes.

The earlier issue #39 comment on 2026-11-14 framed @bulleteyedk as the owner of a mid-April copy of part 720888559. The primary Reddit thread now clarifies the distinction: the archive is of the story before the target chapter existed, not the final target chapter. Do not repeat the earlier assumption that it is a direct pre-edit witness to part 720888559.

The current target part 720888559 was created 2019-04-17T23:06:03Z and last modified 2019-07-23T23:12:04Z. The final 0.777 BTC escrow was funded after that modification on 2019-07-30. The author's July 30 update says one twist was removed and the paragraph separator changed to CRLFCRLF. Thus the unresolved evidence remains a July 22–31 capture, a hash, a screenshot, or some other contemporaneous copy of part 720888559—not the April 15 archive.

## Evidence chain

- Primary Reddit thread: https://www.reddit.com/r/Grycoin/comments/cgkpbb/777_mbtc_quizchain_last_block/
- @bulleteyedk archive clarification: comment permalink https://www.reddit.com/r/a%3At5_11rekg/comments/cgkpbb/comment/p800v0x/
- Public issue #39 and 2026-11-14 request: https://github.com/floflo777/open-crypto-puzzles/issues/39
- Target Wattpad part: https://www.wattpad.com/720888559-second
- April 15 archive: story ID 184148284; only part 717956015 (“FU AOI”) existed then.
- Target part metadata: created 2019-04-17T23:06:03Z; modified 2019-07-23T23:12:04Z.
- Final funding/revision: 2019-07-30.
- Current chapter: paragraph text is certified against Wattpad per-paragraph IDs for 272/273 entries; the remaining duplicate “What?” ID is explained by Wattpad's duplicate-ID salt, not an edit.

## Next actions

1. Seek a July 22–31 capture of part 720888559 from the original author, contemporaneous solvers, browser caches, Reddit attachments, or archived copies.
2. Ask @bulleteyedk specifically whether any separate July 22–31 file, screenshot, text copy, hash, or notes exist; do not ask for the April 15 archive as though it were the target chapter.
3. If the April archive is shared, preserve raw bytes and metadata. Use it to test the old Wattpad reader's paragraph/line-break/copy behavior against known saved paragraphs, not as the missing final chapter.
4. If any target-era artifact is recovered, preserve raw bytes before normalization. Compare punctuation, capitalization, paragraph order, hard line breaks, NBSP, and trailing spaces.
5. Do not treat an April snapshot as the final answer. Determine which edits occurred before the July 23 save and which further change was introduced by the July 30 rehash.

## Current compute status

The corrected S1 implementation changes the first and final alphabetic character of each selected paragraph. The previous run 52130007539 used an incorrect first-sentence-end transform and must not be cited as authoritative. Corrected run 52133696429 has been created but is queued. Other bounded experiments remain queued behind the existing GitHub Actions load.
