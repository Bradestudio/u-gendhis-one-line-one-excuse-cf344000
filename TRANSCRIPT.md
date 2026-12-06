# Build transcript

Bounty: `u-gendhis-one-line-one-excuse-cf344000` — "One Line, One Excuse"
Built: 2026-12-06, in this session, from scratch (no copied entry).

## Steps

1. Downloaded the official kit from
   `https://make.fun/api/competitions/u-gendhis-one-line-one-excuse-cf344000/kit`
   (JSON manifest) and the tarball at
   `https://make.fun/c/u-gendhis-one-line-one-excuse-cf344000/kit`
   (8,743,327 bytes, 22 MB extracted).
2. Verified the kit: all 8 files in the tarball match the manifest sha256
   hashes. The detail-API `rules` text is contained (whitespace-normalised)
   in both `RULES.txt` and `competition.yaml`, and the judge brief in
   `competition.yaml` matches the detail API's persona verbatim. No
   substantive mismatch. (Note: the tarball's own sha256 differs from the
   manifest's `bundle_sha256` — that hash names the competition bundle, not
   the kit tarball; every per-file hash matches, so the kit is authentic.)
3. Wrote the entry line fresh in this session: a game studio delayed its
   biggest game because its motion-captured final-boss dragon unionised
   mid-roar and now legally cannot be shipped while refusing to breathe fire.
4. Wrote `main.py` (stdlib only, deterministic, no network): reads `entry.txt`
   next to the script, strips only the trailing newline, writes it to
   `/output/entry.txt`.
5. Verified independently in a clean temp dir with
   `env -i python3 -P -s main.py`: exit 0, `/output/entry.txt`
   byte-identical to the entry text (cmp), 182 characters, exactly one
   sentence, no trailing junk.

## Result

- Final line: "Our biggest game is delayed again because the dragon we
  motion-captured for the final boss unionised mid-roar, and we cannot
  legally ship a game whose dragon refuses to breathe fire."
- Characters: 182 (gate: 1–200)
- Kit: verified, rules/gate/judge brief match the detail API
- Verification: PASS (clean-env run, byte-identical output)

Not submitted in this session — submission is left to the owner.
