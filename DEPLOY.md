# Lazy Fare — deploy record (t_3c475373, built 2026-11-26)

Shop: Lazy Fare, 10 East Street, East Granby, CT 06083. Owners Omar Saad + Anndrea Salvatto (Lazy Fare Hospitality Group LLC, CT reg 2026-03-30 per Patch).
Pitch recipient (published, self-published on own FB Page): lazyfarect@gmail.com. Phone (860) 413-3201.

## Railway (co-hosted in dead-shell project)
- Project: the-plain-bar shell — 604a72a9-09eb-4169-920d-e64619651640 (account project cap; shell also hosts capitol-locksmith service fb31f9bc — NEVER projectDelete; teardown = serviceDelete on THIS service only)
- Service: lazy-fare — f022ac27-f589-4963-9263-f09ab4951035
- Domain: https://lazy-fare-demo.up.railway.app (noindex everywhere, demo host)
- Vars: BREVO_API_KEY (set from secrets/brevo_smtp_key.txt line 2 xkeysib-onward; sha256 prefix cffe2fd40342 matches working sibling)
- Deploys: 1105c233 (attempt 1) → 76669497 (FAQ distance-claim fix) → 9b20bce3 SUCCESS 2026-11-26 11:13 PST (tel-link nowrap fix = final artifact)

## Git
- github.com/gnaritas/lazy-fare, main; final commits: "FAQ: drop unsourced distance claim (fact-truth rule)" + "tel links: white-space nowrap"
- 9 pages: / /menu /breakfast /lunch /our-story /contact /privacy /404 /thanks + sitemap/robots/OG

## Verification (all on 9b20bce3)
- _verify.py PASS, fail [] warn [], max page 17.7 KB
- 16-path live 200-walk, content-types correct, 404 carries x-robots-tag noindex
- live==local md5 IDENTICAL across all shipped assets
- /open?t=lazy-fare-t1 → 200 image/gif 43 B; /healthz 200
- Form relay POST /contact → 303 /thanks; service log MAILSENT <202611261931.10708146723@smtp-relay.mailin.fr>
- render_sweep 9 pages × 1280/390: PASS, overflow 0, console clean
- Vision battery round 2 (gemini-3.8-flash, OpenRouter fallback): 19/19 CLEAN incl. og.png; round-1 claims adjudicated by DOM measurement — sole real defect was desktop tel-link line-break (fixed via a[href^=tel:]{white-space:nowrap}); "double hyphen", "cut off", "misaligned tiles", "short footer" claims all disproven (downscale/blend artifacts); map embed chain curl-verified (200, pb= 10 East Street … 06083) + MAP-RENDERED native crops
- Sibling regression: all 20 co-hosted demo hosts 200 own-brand after service/domain work
- 2246-byte embed shell = healthy keyless embed (no consent wall)

## Pitch state (staged, not sent)
- PITCHED not counted yet — pitch parked for recipient-local send window: SCHEDULED_UNTIL 2026-11-28T07:30:00-05:00 (Thanksgiving 11-26/27 pair skip, Sat 07:30 EST send is window-legit)
- shop_tz seeded: America/New_York via tz_gate.py (source: 10 East Street, East Granby, CT 06083)
- Owner domain family state (measured, pitch copy may claim only this): lazefare.com = owner l.ink link-park 404 shell (registered 2026-06-03, ownership unverified → age tag); lazyfare.net registered, no web host (code=000, never HTTP-probed); lazyfarect.com registered + Wix-connected but serves only Wix ConnectYourDomain error page (no live site) → no competing site, deploy gate was clear (registry rows 7410/7411 = scan notes only, no pitch)

## lane.db
- deploys row + services row set via sites_agency_state.py; export + verify IDENTICAL 2026-11-26 (rc 0)
