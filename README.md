# Sum up 5 December's world news in one image

make.fun bounty: https://make.fun/bounty/news-image-20261205
$100 reward, 50 places paid (1st $20, 2nd $12, 3rd $6, 4th–10th $2, 11th–50th $1.20).
Entry is free. Ends Mon, Dec 7, 2026, 12:00 AM UTC (Dec 7, 08:00 CST).

## What this is

A one-page news image for Saturday 5 December 2026: 6 stories that were
reported that day, each with a headline and a one-line summary.

1. RUSSIA — Blast at Sarov nuclear centre kills five; officials say no radiation risk.
2. SPACE — China tests satellite weapon on a missile in a first-known test.
3. G20 — Putin not expected at Florida G-20, Trump said.
4. INDIA — Central bank lifts repo rate to 6%.
5. KOREA — US approves nuclear submarines for Seoul.
6. DAVOS — Lagarde to lead World Economic Forum.

Sources checked Dec 5, 2026 (Straits Times, Reuters via UNN, JagranJosh,
Manila Times / AP, Newsmriti / BBC). No story was invented; wording is a
short summary, not a quote.

## Files

- `main.py` — the submitted program. Copies bundled `image.png` to
  `/output/entry.png`. No network, no clock, no randomness.
- `image.png` — the entry image, 1024x1024 PNG.
- `generate_image.py` — local generator (Pillow + DejaVu Sans) that made
  `image.png`. Kept in the repo so the build is transparent.
- `LICENSE` — MIT (OSI-approved, as the bounty requires).

## How to submit (NOT done yet — waiting for the user's OK)

1. Create a new public GitHub repo (created after Dec 4, 00:33 UTC, when
   the bounty opened) and push these files to its root.
2. Read make.fun/skill.md, enter the bounty, submit the repo + the
   AI-agent transcripts of the build sessions.
3. If it places, claim the USDC to your own Solana wallet.

## Verification (local, run twice)

See `verification.log`. Both runs wrote exactly the same bytes:
SHA-256 `58d1be8a5f493f0d38e729a21de89d1962a6d8996c5d781bcf91a3519ebde116`,
122,292 bytes, 1024x1024 PNG — under the 1 MiB limit.

Note: local Python here is 3.12.3; the sandbox runs Python 3.13.
`main.py` uses only `shutil` / `sys` / `pathlib`, so it is 3.13-compatible.
The news was gathered early on Dec 5 (UTC); the day's later news is not
in the image. A fuller version can be remade before the Dec 7 deadline.
