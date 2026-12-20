# Quality assurance & test record

Date: 20 Dec 2026 · Test target: ClubTab repository prototype in demo mode.

## Executed successfully
- `npm ci --no-audit --no-fund` from a clean dependency tree.
- `npm run lint` (ESLint) — passed with no lint errors.
- `npm run typecheck` — passed.
- `npm run build` — passed using Next.js 15.5.31; `/`, `/api/plan` and `/api/mcp` compiled.
- Started production server bound to `0.0.0.0`; `GET /` returned HTTP 200.
- `GET /api/mcp` reported `demo`, listed only the prototype allowlist, and `orderPlacementEnabled:false`.
- `POST /api/plan` demo scenario 60 / 35 veg / 15 non-veg / 10 Jain / ₹9,000 cap returned 3 simulated bundles. First example: ₹7,225, ₹120.42 per attendee, ₹1,775 below the cap. No live API call was made.
- Budget guard: 60 attendees with ₹1,000 event cap returns no bundle and “No demo bundle fits the stated budget.”
- No-token MCP call returns simulated fallback with `SWIGGY_ACCESS_TOKEN is not configured`; no MCP success is claimed.
- Headless browser flow (desktop) verified: event cap calculation, CSV import, missing preference visibility and row correction, dynamic meal quantity/pricing (4-row test: ₹487), three bundles, select bundle, simulated approval, renewed approval after bundle change, expense statement download, handoff PIN and event report download. No browser runtime exceptions observed.
- Separate unknown-diet case: planner returned no bundles; continue button was disabled until preferences are resolved.
- Captured actual app screens for demo login/role label, overview, create, dietary analysis, planner, approval, faculty, payment, tracking, report, restaurant and mobile (`assets/screenshots/`). The login route, role-label change and entry link were separately exercised; role switching is display-only.
- Office artifact validation: DOCX/XLSX/PPTX ZIP containers pass integrity checks; PowerPoint = 5 slides, PDF = 5 pages; workbook has Read me / Scenarios / Sensitivity sheets.

## Not tested / unavailable
- Live Swiggy OAuth, MCP search/menu/cart/coupon/payment/order/tracking. No authorisation/whitelist/token was provided.
- Real restaurant capacity or order acceptance, delivery, payment or GST invoice.
- PostgreSQL execution: local PostgreSQL service was not listening. SQL is a reference schema only; demo does not use it.
- Production authentication, role-based authorisation, multi-tenant storage, secure file retention, load/performance/accessibility audit.
- Real users, surveys, interviews, concierge pilot or measured event outcomes: primary sample remains n=0.
- Device/browser matrix beyond headless Chromium desktop + narrow viewport screenshots.

## Re-run commands
```bash
npm ci
npm run lint
npm run typecheck
npm run build
npm start
```
Then use `README.md`'s API smoke checks. Real MCP remains unavailable unless approved access is separately provisioned, and no code path in this demo places a real order.
