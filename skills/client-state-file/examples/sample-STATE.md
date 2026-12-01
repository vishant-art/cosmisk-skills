# Acme Tees STATE (updated 2026-01-15 18:40)

Read this first for any work on Acme Tees. Overwrite at session end; keep it near 50 lines.
History: acme-history-2026-q1.md. Change log: acme-changes.jsonl.
All names and numbers in this file are examples.

## Scope
- Ours: the two prospecting campaigns and the catalogue campaign.
- Never touch: retargeting campaign (client's in-house team), app-install campaign (judged on installs, not sales).
- Store ratio below includes in-house retargeting spend, about 15% of total.

## Access
- Ads: env var META_ACCESS_TOKEN (read and write). Store: env var SHOPIFY_ACCESS_TOKEN (read only).
- Old read-only token expired 12 Jan; do not use it.

## Targets and rules
- Judge: store net sales / ad spend, India only, same days.
- Target 4.0. Break-even 2.2 (client shared, 3 Jan).
- We decide and apply ad changes; new campaigns need the client's OK.
- Rules learned: raise only with 8+ purchases in 3 days (10 Jan); never cut on one bad day (8 Jan).

## Live now (numbers to 14 Jan)
- Prospecting broad: 12,000/day, 7d 4.3 on 96 purchases, 3d 4.6 on 41.
- Prospecting interests: 6,000/day, 7d 3.1 on 30, 3d 2.7 on 11. Falling.
- Catalogue: 10,000/day, 7d 5.2 on 88, 3d 5.5 on 39.

## Site, offer and stock (checked 15 Jan 17:50)
- Offer: 15% off with code NEWYEAR, ends 20 Jan.
- Blue tee: S and M at zero. Two ads link to it, paused today.

## Last changes (15 Jan)
- Catalogue 10,000 to 12,000/day: 3d 5.5, full spend yesterday, rising.
- Paused 2 blue-tee ads: out of stock.
- Full log: acme-changes.jsonl, rows 41-43.

## Open asks
- Restock date for blue tee, asked 13 Jan, no reply.
- New product photos for February, asked 10 Jan, promised by 18 Jan.

## Next
- 16 Jan 10:00: score the catalogue raise; undo if 3d falls under 4.0.
- 16 Jan: decide on prospecting interests (trim 20% if 3d stays under 3.0).
- Re-ask restock date.
