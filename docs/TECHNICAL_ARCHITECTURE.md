# Technical architecture & integration boundaries

## Delivered prototype architecture
```text
Browser (Next.js/React)
  ├─ event wizard / CSV parser / dietary correction / budget UI
  ├─ demo state in localStorage (demo data only; no authentication)
  └─ same-origin routes
       ├─ POST /api/plan → budget-aware simulation OR server-only restaurant search adapter
       └─ POST /api/mcp → strict allowlist of read-only/discovery/cart-read MCP tools
                            ↓ Authorization: Bearer from server env only
                       https://mcp.swiggy.com/food
Optional PostgreSQL schema (setup documented; no DB required by demo)
```

## Runtime choices
- Next.js 15.5.31 App Router, React 19.2, TypeScript 5.7, Node 20+; no external UI component library.
- CSV is parsed in the browser; no upload endpoint or attendee data transmission. Production should move parsing server-side only where required, use temporary encrypted storage, strict retention and minimum-necessary fields.
- The demo persists state in browser `localStorage`; it is not a multi-user database. SQL in `database/` is a reference schema for a later authenticated pilot.
- MCP adapter in `backend/swiggy-mcp.ts` is server-only and checks a fixed allowlist. No secret is bundled into the browser.
- No external AI model is used. Dietary parsing is deterministic keyword matching; ambiguous labels remain `other`/`missing` for human correction.

## MCP verification and proposed call map
**Verified from Swiggy Builders Club docs (access checked 20 Dec 2026):** Food server endpoint is `POST https://mcp.swiggy.com/food`; external clients use OAuth 2.1 + PKCE, and require appropriate access/whitelist. The following names/parameters are from the official reference pages, not guessed. Exact payloads can evolve; re-check before production.

| Tool | Documented core input | Role in proposal | In current UI / adapter |
|---|---|---|---|
| `search_restaurants` | `query` required; optional `addressId`, `latitude`+`longitude`, `offset`; use returned OPEN status | Discover restaurant candidates by query and delivery location | Adapter can perform `search_restaurants` only when server token exists. Current plan query is `thali`, no event geocode supplied. Discovery output is shown separately; it is NOT turned into food bundles. |
| `get_restaurant_menu` | `restaurantId` required; location input `addressId` or coordinates required; `page`, `pageSize` optional | Inspect categories/items and stock | Documented; not auto-called because demo has no resolved address/restaurant selection. |
| `search_menu` | `query` required; optional address/coords, `restaurantIdOfAddedItem`, `vegFilter`, `offset` | Search dishes and customisations; verify `inStock` | Documented, not called in demo path. |
| `update_food_cart` | `restaurantId`, `cartItems` required; address/coordinates optional; only one restaurant per cart | Add confirmed menu IDs; cart can be replaced when restaurant changes | Not enabled in adapter. Requires exact live menu IDs/variants and user confirmation. |
| `get_food_cart` | `addressId` required; optional `restaurantName` | Refresh final cart pricing, payment options and offers | Adapter allows read but demo does not call it. Do not treat an auto-suggested coupon as applied without positive discount. |
| `fetch_food_coupons` | `restaurantId`, `addressId` required; optional `couponCode` | Display eligible offers | Adapter allows it only as a future read step; address/restaurant selection not connected. |
| `apply_food_coupon` | `couponCode`, `addressId` required (reference) | Apply user-selected coupon | Not allowed by prototype adapter. Requires refreshed cart. |
| `get_payment_options` | Cart/address context required by current schema | Show only supported methods | Not enabled. No payment integration. |
| `place_food_order` | `addressId` required, optional `paymentMethod`, `intentApp`, `generateUPIQR`, `noteToRestaurant` | User-confirmed order only | **Not exposed or called.** Official docs require explicit confirmation, cart summary, address and correct payment state. No order may be placed by this deliverable. |
| `track_food_order` | optional `orderId` | Read tracking after real placed order | Documented but not connected; app timeline is simulation only. |
| `get_food_delivery_status` | `orderId` required | Structured live ETA where enabled; respect `pollIntervalSec`, stop at terminal flags | Not connected. No GPS/ETA claim. |

The feature names are subject to reference changes. `get_food_cart` is tied to one Swiggy account/session; do not invent IDs. For bulk quantity planning, a single restaurant's item/capacity and item quantity rules need real confirmation. Do not imply the MCP accepts scheduling or faculty approval. No scheduling or XL-fleet selection tool was verified.

## Auth and security
Swiggy docs describe OAuth 2.1 + PKCE, dynamic client registration for supported clients, exact redirect URI constraints and rotating refresh tokens. This repository does not implement OAuth, consent or refresh-token storage. `SWIGGY_ACCESS_TOKEN` is a server-only, short-lived placeholder environment variable to illustrate the adapter boundary; do not commit it. For a real product, use approved onboarding and a secure token vault; never paste a user token into source control. Production access is invite/whitelist dependent per Swiggy docs.

## Proposed production data model
See `database/DATABASE_SCHEMA.sql`. Tenant-scoped campus/club, membership, event, attendee preference, bundle, order snapshot, approval audit, payment/invoice reference, handoff, restaurant capacity response and event report. Strong tenant filters and role authorization at API boundaries are mandatory. Store only hashed handoff codes, access-scoped signed approval tokens, append-only audit events and clear attendee deletion windows. Allergies are sensitive; avoid broad exposure in faculty and restaurant views.

## Known production blockers
1. Swiggy MCP allowlist and authorised OAuth session; verify current schemas and transport handshake.
2. A verified delivery address/coordinates; college venues may not geocode or be eligible.
3. Bulk menu item IDs, variants, cart caps/order-value rules, minimums, price and stock; no inventing.
4. Restaurant acceptance/capacity and prep lead time; no partners enrolled.
5. Scheduled delivery/arrival requirement is not established as supported by Food MCP.
6. Production identity, club verification, faculty role/approval notifications and secure storage.
7. Tax invoice and payment integrations; never present our expense preview as GST invoice.
8. Privacy, dietary/allergen safety, refund/cancellation, service-level and operational support design.

## Scaling hypothesis
Start as a lightweight event-mode inside existing Swiggy account/cart rather than a new standalone marketplace. A campus pilot has a bounded set of clubs, a curated restaurant radius and manual operations backstop. Expand only where frequency, incremental order share and contribution after variable servicing costs are demonstrated.
