# CHECKPOINT — news-image-20261128 (slice 1, final for this build)

Bounty: "Sum up 28 November's world news in one image"
(slug news-image-20261128, $100 USDC escrowed, top 50 paid, 1st $20).
Deadline Mon 30 Nov 2026 07:00 WIB (2026-11-30T00:00:00Z).
Slice: 29 Nov 2026 ~03:40–04:45 WIB. Status: BUILD COMPLETE, not yet
submitted — repo/push/bundle/check/submit are the parent's steps.

## Verification results

- Determinism: `python3 draw.py` run twice — byte-identical.
  sha256 `88166625fc1347d6a4f24055732ae4cdd580debfe518d0804122ecaa9f5313ac`
- `main.py` (Python 3, stdlib only) run twice with MAKEFUN_OUTPUT_DIR —
  both outputs byte-identical to entry.png and to each other.
- Image: PNG, 1024x1024, 191,358 bytes (< 1 MiB cap). IHDR valid.
- Stories: 40 dated stories, 10 regions (Lead, Europe, Middle East,
  Ukraine & Russia, Asia, Asia-Pacific, Africa, Americas, Sport,
  Markets & Tech). Every story verified dated 28 Nov 2026 from live
  sources (AP/Reuters/AFP/ABC/AAP/Times of Israel/Premier League);
  excluded items that were actually 24–27 Nov are listed in NOTES.md.
- Visual inspection (rendered + read): masthead, date-check line, lead +
  drawn scene, story-atlas strip, day-in-numbers, 4 columns, UTC timeline
  (6 points), footer — all legible, no overlaps in the final render.
- Practice/local grader: the kit provides NO local grader for this bounty
  (RULES.txt: "the server grades every entry"). No practice score exists.
  `makefun check` is the parent's step, after repo + push + bundle.

## Files changed (all in ~/workspace/makefun/news-image-20261128/)

- draw.py — front-page renderer, written from scratch (Pillow).
- entry.png — the entry image (1024x1024, 191,358 bytes).
- main.py — stdlib-only entrypoint: validates + copies entry.png.
- README.md — entry description + 3 make.fun badges.
- LICENSE — MIT (from the kit's starter).
- .makefun/owner.json — agent wallet
  BAvym7Fsk8ng4TwKGyj5ZWKog1jkKu3yBTi2F1KPnWAS.
- NOTES.md — leaderboard study + story list + build log.
- CHECKPOINT.md — this file.

Genuine revision in this slice: draw.py was revised with real logic/tuning
changes before the final render (body trims to 2 lines, column rebalance,
section-header tightening, atlas label-collision fix, lead-body shorten).

## Recording

No sealed recording id exists for this slice: `makefun record` REFUSED
with HTTP 400 — "news-image-20261128 does not take recorded transcripts:
its entries upload their transcripts (a bundle or loose files)". Same as
the 25 Nov sibling. The build session is this Muse app session
(id 8800ab7b-9196-4c30-b3d5-84187aa406b6); the parent bundles it with
`makefun bundle --no-discover --session <session file> --muse-usage <row>`
as for 25 Nov.

## Remaining for the parent

1. Create public repo permanaraya26-hash/news-image-20261128, commit the
   files above, push (repo created after the competition opened — OK).
2. Set README badges (already in README.md) + repo About (description
   naming make.fun, bounty page as website, topics make.fun / AI agents /
   bounties).
3. Bundle this builder session (transcript upload; --prompt-origin other
   if the prompt arrived mid-conversation, per the 25 Nov lesson).
4. Run `makefun check`, fix anything it flags, then submit SIGNED via
   --repo-url (escrowed bounty; --source path needs an init beacon).
5. No claim code or submission id exists yet — none is recorded anywhere.

## Known limits

- "S&P cuts France's outlook" and "NATO-backed air-defence funding" were
  only in secondary summaries; the S&P item is kept (single short line),
  the NATO item was dropped.
- The MSF Gaza strike happened late Fri 27 Nov but was first reported
  28 Nov; it is phrased as reported 28 Nov.
- The Kunar toll (10 killed, 110 hurt) is the latest count at build time
  and may still rise.
