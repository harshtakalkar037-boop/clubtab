# Swiggy Food for Thought 2.0 — submission checklist

**Checked against official competition page on 20 Dec 2026.** Deadlines are close; the page says dates after registration are subject to confirmation. Use the registered team's official form/email as final authority.

## Official rules and format
- [x] Competition asks “What should Swiggy build next for India’s college students?” and encourages natural fit to Swiggy food, dining, delivery, affordability, campus occasions and AI [official page].
- [x] Evaluation weights: business case 70%, prototype demonstration 30%.
- [x] Business case up to five slides, covering campus insight, proposed solution, user journey/experience, business impact and execution plan.
- [x] Prototype video: short functional or simulated prototype walkthrough; MCP use where relevant.
- [x] Campus-level primary validation is required by the official page.
- [x] Confidentiality: do not publish/showcase/share prototype/material publicly without Swiggy prior approval.
- [x] Eligibility: team 2–4 students from the same college; every member must register for Student Rewards; one team per student; no team changes after registration close.
- [x] Official site lists registration close 7 Dec 2026; submission 22 Dec 2026; Round 1 31 Dec 2026; finale 15 Jan 2027. Post-registration dates may be subject to confirmation. Submission page asks for the business case PDF and accessible prototype video link.
- [ ] Confirm the registered team's actual submission deadline, PDF size/page rules, video duration, platform, access permissions and any prescribed naming/consent rules using the actual registered submission form / organizer email. Do not infer from secondary pages.
- [ ] Team registration status, team size, same-college membership and Student Rewards completion must be checked by the team; not verifiable in this repository.

## Deliverables in this package
- [x] Five-slide PowerPoint business case (`presentation/CLUBTAB_PRESENTATION.pptx`).
- [x] Five-slide PDF for the expected submission format (`presentation/CLUBTAB_PRESENTATION.pdf`).
- [x] Business case Word document (`docs/CLUBTAB_BUSINESS_CASE.docx`).
- [x] Runnable Next.js prototype source and dependencies.
- [x] README, `.env.example`, `.gitignore`, `LICENSE`, `package-lock.json`.
- [x] PostgreSQL reference schema and synthetic seed.
- [x] Research instrument and explicit n=0 disclosure (`docs/PRIMARY_RESEARCH.md`).
- [x] Editable unit economics workbook (`docs/UNIT_ECONOMICS.xlsx`).
- [x] Competitor analysis, architecture, demo script/flow.
- [x] Prototype screenshots captured from local running application under `assets/screenshots/`.
- [ ] Actual organiser/faculty/restaurant primary validation. **Blocking requirement. Current n=0. Do not claim otherwise.**
- [ ] Record the actual 90-second walkthrough only after script facts reflect the exact final version and the team has consent/access to record.
- [ ] Confirm inaccessible/privately shared video link works for judges from a logged-out or intended reviewer account.
- [ ] Keep GitHub private; do not use a public repo or public video. Share via registered competition submission only.

## Evidence and prototype claims
- [x] Official competition brief / deadline / confidentiality page reviewed.
- [x] Official Food MCP auth and tool references reviewed; no tool names or params were invented in project docs.
- [x] Actual live Swiggy MCP test? **No.** Access/whitelist and OAuth token not available. Current UI and price bundles are simulation.
- [x] Actual order placed? **No.** Application intentionally does not expose `place_food_order`.
- [x] Actual payment or tax invoice? **No.** Expense statement is explicitly simulated and not a GST invoice.
- [x] Actual restaurant commitment / capacity confirmation? **No.** Partner desk is simulated.
- [x] Actual rider ETA/GPS? **No.** Tracking is a simulation.
- [x] Actual survey or interview results? **No; n=0.** Only survey protocol is provided.

## Pre-submit critical checks
1. Complete a consented, truthful campus validation and update slide 1 / research docs with actual n, date, method, limitations and only permissioned quotes.
2. Obtain real MCP access only through approved Swiggy process. If absent by deadline, keep the demo explicit as simulated and do not claim a live MCP demonstration.
3. Re-run `npm ci`, `npm run lint`, `npm run typecheck`, `npm run build`; test the full journey from a clean browser state.
4. Verify no real token, student PII, real address, account login or private material appears in repository, screenshots or video.
5. Confirm the 5-slide PDF is exactly five pages and opens; inspect fonts, clipping and contrast at presentation size.
6. Reconcile event prices and budget arithmetic; state all assumptions in slide and workbook.
7. Verify team complies with same-college and Student Rewards conditions; registered team email/name matches submission form.
8. Confirm submission and video sharing settings exactly match organizer instructions. No public GitHub, YouTube, Drive, social media or public demo until approved.

## Remaining blockers (not hidden)
- Mandatory campus evidence has not been collected.
- Official deadline may be only two days away as of 20 Dec; user/team must confirm current registered-team submission instructions.
- No participant/team registration details were supplied.
- No Swiggy allowlisting/OAuth token, live MCP call, or restaurant capacity partner is available.
- Base unit-economics case is negative after assumed pilot fixed cost; economics are not validated.
