# Demo flow / recording runbook

## 60-person technical workshop scenario
- Name: Engineering Design Workshop (synthetic demo event)
- Date/time: 26 Dec 2026, food arrival at 16:00 (sample only)
- Venue: Sample College, Pune (fictional placeholder)
- Registration split: 35 vegetarian, 15 non-vegetarian, 10 Jain; one sample allergy-note row in browser data only
- Budget: 60 × ₹150 = ₹9,000
- Recommended demo bundle: 35 veg boxes × ₹112 + 15 chicken meals × ₹135 + 10 Jain meals × ₹128 = ₹7,225; ₹120.42/person; ₹1,775 under the ceiling. **All names, prices, capacity and ETA are illustrative, not real menus/offers.**
- Handoff PIN: app demo state currently displays `4829`. Use only for the simulated event.

## Start the demo
```bash
npm ci
npm run dev
```
Open `http://localhost:3000`, use a clean browser context, and keep the “DEMONSTRATION DATA” banner visible. The application uses localStorage; reset the browser site data for a fresh run.

## Click path
Overview → Create event → Dietary analysis → Food planner → Approvals → Faculty view (optional) → Payment & invoice → Order tracking → Event report. All ten views are available from the left nav. In a short submission video, prioritise CSV, budget bundle, approval, expense disclaimer and post-event report.

## Safety and claims
No actual Swiggy MCP connection, menu response, cart, coupon, order, payment, invoice, restaurant acknowledgement, scheduled delivery, location/GPS, participant research or measured outcome exists in this package. A server-side MCP adapter path is available only with an authorised token, but live access was not provisioned. An `/api/plan` result in demo mode is deterministic local simulation. No `place_food_order` tool is exposed. Do not change these status labels in a recording.
