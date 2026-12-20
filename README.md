# ClubTab by Swiggy — event food, organised

**Competition concept prototype. Not an official Swiggy product or endorsement.** ClubTab proposes a verified event-food workflow for college clubs: event details → registration/dietary analysis → budgeted food proposal → faculty approval → (future) Swiggy cart → expense close-out.

> **Current state:** complete runnable simulation prototype + verified-reference business materials. Live Swiggy access is **not configured**. No real orders, payments, invoices, rider tracking, restaurant acceptances, or campus primary research are represented as completed.

## Competition timing and submission caution
The official Food for Thought 2.0 page currently lists registration close **7 Dec 2026**, business-case/prototype submission **22 Dec 2026**, Round 1 results **31 Dec 2026**, and finale **15 Jan 2027**. It says dates after registration are subject to confirmation; verify the registered-team submission form and email before sending. Today is 20 Dec 2026: do not assume new-team registration is possible. Every participant must have Student Rewards; teams are 2–4 from one college. Business case: up to 5 slides, 70%; prototype video: 30%; campus-level validation is a stated requirement. Prototype/submission materials must not be published publicly without Swiggy's prior approval. Primary research is not included as a claimed result in this repository; see `docs/PRIMARY_RESEARCH.md` and checklist.

## Repository map
```text
CLUBTAB/
├── README.md · LICENSE · .gitignore · .env.example · package.json · package-lock.json
├── frontend/                 Next.js app (all 10 interactive workspace screens)
├── backend/swiggy-mcp.ts     server-only Food MCP adapter, allowlisted tools
├── database/                 PostgreSQL reference schema and synthetic seed
├── docs/                      business case, primary research, model, competitors, architecture, checklist
├── presentation/              five-slide PPTX + exported PDF (when generated)
├── demo/                      90-second narration and shot-by-shot flow
└── assets/                     diagrams and prototype capture
```

## Run locally (demo, no credentials)
Prerequisites: Node.js **20.9+** and npm. From this directory:
```bash
npm ci
cp .env.example .env.local   # optional; leave demo settings unchanged
npm run dev
```
Open http://localhost:3000. A separate demo-only role picker is at http://localhost:3000/login; it does not authenticate or connect to Swiggy. `npm run dev` starts on `0.0.0.0` for preview environments. The demo works with no API key and no database.

### Validate / production build
```bash
npm run typecheck
npm run lint
npm run build
npm start
```
`npm run build` compiles the Next.js app in `frontend/`.

## Try the demo journey
1. Overview → **Create event**. Demo event: 60 attendees × ₹150 = ₹9,000 cap.
2. Dietary analysis → upload a CSV with headers such as `Name,Registration ID,Dietary preference,Food allergies`, or load the 60-person demo split. Use row dropdowns to correct categories. Unknown/other preferences are not silently assigned; the planner blocks incomplete profiles.
3. Food planner → **Refresh options**. In demo mode the optimizer calculates meal quantities and totals from the current split; every price, restaurant, menu, capacity and ETA is **simulated**.
4. Choose a bundle → Approval. Use faculty simulator controls to approve/reject/request revision. Approval is browser-local and not an email or legal sign-off.
5. Payment & invoice → download the simulated expense statement. It is explicitly not a GST tax invoice; no payment occurs.
6. Tracking → advance simulated status and confirm handoff using the demo code shown on screen. No GPS/order exists.
7. Event report → download report or reuse configuration. Delivery, feedback, waste are not claimed as measured.
8. Faculty view and Restaurant desk show simulated proposal-only interfaces.

### Seed data
All named demo restaurants are fictional labels. All dashboard/history counts and event values are illustrative. CSV data is processed locally in the user's browser; no rows are sent to an API. Do not upload real attendee records in a public demo.

## Swiggy Food MCP integration
Official docs reviewed 20 Dec 2026: [Food reference](https://mcp.swiggy.com/builders/docs/reference/food/) and [Authentication](https://mcp.swiggy.com/builders/docs/start/authenticate/). The server uses OAuth 2.1 + PKCE and access is subject to account/access setup. This repository does not implement the OAuth onboarding/refresh-token vault. `.env.example` includes placeholders only.

- `/api/plan` makes a **restaurant-discovery-only** server-side `search_restaurants` call when `SWIGGY_ACCESS_TOKEN` exists. It does not turn results into a live menu bundle: live menu items, quantities, stock, capacity, event venue geocoding, final cart amount and delivery schedule have not been validated. Any displayed bundles remain marked illustrative.
- `/api/mcp` permits a small fixed list of documented Food calls (`search_restaurants`, `search_menu`, `get_restaurant_menu`, `fetch_food_coupons`, `get_food_cart`). No arbitrary MCP tool name is accepted.
- No update-cart or place-order is exposed. We intentionally cannot place a real order. Swiggy docs require explicit confirmation before `place_food_order`, the exact delivery address and payment method, and additional UPI confirmation steps.
- Correct location, available restaurant, menu stock, variant/add-on IDs and cart state must come from live MCP responses; a cart belongs to one restaurant. Live coupon/amount requires refreshing cart. MCP scheduling, faculty approval and XL Fleet selection are not assumed.
- Never commit access tokens. Do not add real OAuth tokens to `.env`, screenshots, video or GitHub. Request authorised access first and consult Swiggy's current MCP terms/whitelist. Live MCP calls were **not** tested in this workspace.

## Database instructions (optional reference only)
The prototype uses local browser state; database is not required. For a future PostgreSQL instance:
```bash
psql "$DATABASE_URL" -v ON_ERROR_STOP=1 -f database/DATABASE_SCHEMA.sql
psql "$DATABASE_URL" -v ON_ERROR_STOP=1 -f database/SEED_DATA.sql
```
The SQL is a starting schema, **not production-ready**. It requires row-level security, tenant-specific authorization, migrations, encryption/key management, audit policy, backups, retention and security review. Do not insert real attendee data until these are implemented.

## Testing status
The interactive prototype was exercised in a headless desktop browser across the core roster → bundle → approval → statement → handoff → report flow, including row correction, approval reset after bundle change, downloadable files, unknown-diet guard and no-budget-fit guard. TypeScript, lint and production build are checked in `docs/QA_TESTS.md`. There is no connected Swiggy test account, production DB or campus-user study. For API smoke checks with the server running:
```bash
curl -s http://localhost:3000/api/mcp
curl -s -X POST http://localhost:3000/api/plan -H 'content-type: application/json' \
  -d '{"event":{"attendees":60},"diet":{"total":60,"veg":35,"nonveg":15,"jain":10},"budget":9000}'
```

## Confidentiality and sharing
The official competition terms prohibit public publication/showcase without Swiggy's prior approval. Keep this repository private. Keep the demo video unlisted/private and share only through the competition's requested submission channel with appropriate access. Do not use Swiggy marks in a way that suggests official endorsement; this prototype uses a concept label only.

## Documentation
- `docs/CLUBTAB_BUSINESS_CASE.docx` — standalone proposal and business case
- `presentation/CLUBTAB_PRESENTATION.pptx` — up to five slides; source evidence and hypotheses labelled
- `docs/PRIMARY_RESEARCH.md` — research protocol, instrument and zero-response disclosure
- `docs/UNIT_ECONOMICS.xlsx` — editable scenario assumptions and formulas
- `docs/COMPETITOR_ANALYSIS.md` and `docs/TECHNICAL_ARCHITECTURE.md`
- `demo/DEMO_SCRIPT.md`, `demo/DEMO_FLOW.md`
- `docs/SUBMISSION_CHECKLIST.md`
- `assets/diagrams/clubtab-workflow.svg` and real prototype screenshots in `assets/screenshots/`

Office files can be regenerated with `python -m pip install -r tools/requirements.txt`, then `python tools/generate_office.py` and `python tools/export_submission_pdf.py`.
