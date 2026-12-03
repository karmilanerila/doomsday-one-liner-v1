# REPORT — Doomsday One-Liner V1

- Bounty: u-witty-gecko-78-the-end-is-nigh-funniest-doomsday-c27a533b ($2, WTA 1, FREE)
- Repo: karmilanerila/doomsday-one-liner-v1 (created after opening 21:00 WIB 3 Dec 2026)
- Entry: `main.py` writes one line to `$MAKEFUN_OUTPUT_DIR/entry.txt`
- Line (140 chars, 1 line): "The world ends on April 15th, because the IRS audited the apocalypse and found it three receipts short — and the refund is still processing."
- Local check: PASS — exit 0, 142 bytes / 140 chars, single line, mode 0644, date + reason present, read-back verified.
- Family: bureaucratic-deadline (admin kills the world). V2/V3 reserve different families: calendar-quirk (Feb 29) and tech-clock (2038 rollover) — NOT variations of this angle.

## Best-of-15 (Strict Judge: hook 5 kata pertama, penalti klise, format, punchline, date-fit)

| # | Candidate (short) | Judge note |
|---|---|---|
| 1 | IRS audits apocalypse, April 15th, three receipts short, refund still processing | CHOSEN — date IS the joke, mechanism + beat second + exact number |
| 2 | 2038: 32-bit clocks roll over, ask the sun to wait | Top 5 — strong mechanism, date fits, slightly tech-niche |
| 3 | Feb 29: calendar rents the day out, landlord sold the building | Top 5 — date fits perfectly, mechanism thinner than #1 |
| 4 | Dec 31, 11:59 p.m.: universe hit 'remind me later' 365 times | Top 5 — good beat, 'remind me later' is a known trope |
| 5 | April 1st: nobody believes it for three days (paperwork) | Top 5 — beat second good, April Fools is cliché territory |
| 6 | Feb 2: groundhog panics, takes the planet down | Groundhog Day joke is well-worn |
| 7 | Black Friday: trampled over the last generator | Scene vivid, date-fit loose, no mechanism |
| 8 | Mar 3: sun's auto-renewal fails, card expired 2019 | Mechanism good, date arbitrary (fails criterion 3) |
| 9 | Dec 25: Santa cancels Christmas and everything else | Date fits, but 'Santa cancels' is a thin twist |
| 10 | Lease renewal: landlord raised rent on the apocalypse | Funny, but date is vague ('the day my lease renews') |
| 11 | Spring forward Sunday: universe lost an hour in 2019 | Date vague, mechanism weak |
| 12 | Dentist 9 a.m.: universe would rather end than hear about flossing | No explicit date (fails criterion 1) |
| 13 | Wedding anniversary: 'we need to talk' | No explicit date, generic setup |
| 14 | Sept 1: gym memberships auto-renew, humanity gives up | Date arbitrary, punchline flat |
| 15 | Friday the 13th: universe ran out of luck | Pure label + cliché, no mechanism |

Top-5 head-to-head pairwise: #1 beats #2 (date-fit + beat second), beats #3 (mechanism denser), beats #4 (fresher trope), beats #5 (no cliché). Absolute winner: #1.

## Winner-pattern gate (§4 makefun-winner-patterns)

- (a) Objek spesifik: YES — IRS, three receipts.
- (b) Adegan konkret: YES — April 15th tax-day audit.
- (c) Mekanisme mengejutkan: YES — apocalypse fails an audit (works, not a pun).
- Penguat: angka exact (three), beat kedua (refund still processing), saksi (IRS).
- Gate: 3/3 — LOLOS.

## PAIRWISE vs top-3 pemenang comp tertutup sekeluarga (WAJIB TERCATAT)

Judged blind under THIS comp's judge brief (criteria in order: 1 date+reason, 2 joke lands, 3 date fits joke, 4 invention, 5 tight). Criterion 1 is most important: "a vague answer that skips the date or the joke loses to any prediction that gives a date and a funny reason."

- vs "The Afterbell is a doorbell that rings ten minutes after your visitor gives up" (pitch-tank #1, 780861): MENANG — Afterbell has no date, so it loses criterion 1 outright; our line gives date + reason with a working mechanism of its own.
- vs "My apologies for raising my voice, but your headphones ate eleven meows…" (housecat #1, 772586): MENANG — eleven meows has no date either; our line wins criterion 1 and matches on mechanism (audit kills apocalypse vs headphones eat meows).
- vs "My son asked what the tooth fairy does with all the teeth. 'Building another boy,' I said. 'Nearly done.'" (one-funny-line #1, 820900): MENANG — tooth fairy has no date, loses criterion 1; honest caveat: on pure joke density it is still the benchmark (witness + beat second), but our date-fit is perfect (April 15th IS tax day, criterion 3) and the audit mechanism is comparably surprising.

Kesimpulan pairwise: 3/3 MENANG — GATE LOLOS, layak submit. (Edge comes from the date gate + perfect date-fit, which is exactly what this comp's judge weighs first; the joke mechanism stands on its own and is not a pun.)

## Gates

- Gate 0: can_submit / floor — one-liner, no size floor issue; entry is 140/200 chars. No ABORT condition.
- Gate 2 (blind quality): Best-of-15 + top-5 pairwise + recorded pairwise vs closed winners 3/3 — LOLOS.
- Gate 4: V1, no prior iteration — n/a.
- Zero-defect pre-check: PASS (1–200 chars, single line, UTF-8, date + reason, mode 0644).

## Status

Build + local check + commit + push done. STOP before bundle/submit — parent re-bundles + submits.
