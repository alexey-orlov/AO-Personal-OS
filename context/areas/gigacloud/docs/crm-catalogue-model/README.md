# Creatio: product catalogue data model and processes (simplified)

Two Miro boards Alex shared on 2026-11-30: [data-model.webp](data-model.webp) and [processes.webp](processes.webp). They are his **simplified** picture of the catalogue part of GigaCloud's Creatio CRM; the full object model was not at hand. The board's own caveats: it lists only the important, non-trivial objects (most custom lookups are left out), and every "Product" field points to the `NProduct` object. Below is the same content as text, so an agent can use it without reading the images. Field lists are only what the boards show, not the full schema.

## Data model — objects by functional area

**Products**
- `Product (NProduct)` — ID · Responsible for design · Responsible for delivery (both → `Responsible teams`).
- `Datacenter` — ID. `Product in Datacenters` — Datacenter · Product (where a product is offered).
- `Products in bundle` — Bundle product · Included product.
- `Compatible products` — Base product ID · Add-on product ID (which add-ons go with which base product; per the 2026-11-18 quotes call, a quote offers the add-ons of its base product plus standalone licences).
- `Responsible teams` — ID.

**Components & pricing**
- `Component` — ID · Component group · Vendor · Current price item (→ `Component price items`) · Request (→ `Request`; requests create components and price items, see Processes).
- `Component group` — ID. `Vendor` — ID.
- `Components in Product` — Component · Product (many-to-many: a product is a container of components).
- `Component price items` ("ціни компонентів") — Component · Hardware supplier price (→ `Supplier price history item`) · Quote (a price item can belong to one quote).

**Hardware equipment**
- `Hardware equipment model` — ID.
- `Hardware equipment models in component` — Component · HW equipment model (which equipment models a component maps to).
- `Supplier price history item` ("вхідні ціни на моделі обладнання") — HW equipment model.

**Quotes**
- `Quotes` — ID; also referenced by `Component price items`.
- `Products in quote` — Quote · Product.
- `Components in quote` — Component in product (→ `Components in Product`) · Quote · Product in quote.

**Requests**
- `Request` — ID.
- `Requested components` ("параметри запитуваних компонентів або компоненти для отримання/оновлення ціни") — Request · Component · Product.

**Revisions**
- `Product revisions` — Product · Component · Change type. `Change type` — ID.

**Billing integration** (HostBill)
- `Billing products` — Product. `Billing components` — Billing product · Component in product.

**Product issues & insights**
- `Product Issue`, `Product Insight` — ID each; `Product issues in product insight` and `Requests in product insight` link them (and requests) many-to-many; `Product issue action items` and `Product issue budget details` hang off `Product Issue`.

## Processes (Creatio process names in brackets)

**Product and component lifecycle**
- "Activate product" button → **Product verification**: all fields filled, data consistent [Product catalogue. Publication: Verify draft product].
- "Activate component" button → **Component activation**: fields filled, data consistent, status "Active" [Component activation] → raises the "Component changed" event.
- "Product changed" (fields, discontinuation, DC changes) and "Component changed" (activation, deactivation, fields, added to or removed from a product) → **Revision: creation, approval, notifications** [Revisions. Master process: creation, approval, notify teams, billing integration]:
  - **Revision approval** — of publication, product/component changes, deactivation [Revisions. Approval].
  - **Revision notifications** — notify teams [Revisions. Notify teams and launch billing integration] → **Send to billing**: regenerate billing data (billing products and components) and send the changes to the billing team [Billing. Generate billing data (master process) - new]; also a manual "Send to billing" button.

**Price item creation**
- "Prices → Add directly" button on a component → **Price: add manually** — asks for inputs, creates a price item with the margin calculation method of the component's group [Price item. Create (directly from component)].
- "Create price items" button in Hardware equipment → **Price: bulk-create from hardware equipment prices**, one run per component [Price item. Bulk create (from hardware equipment)].
- Request set to "Completed" / "Roll out" (price-change request → "Roll out"; price upon request, custom hardware or software request → "Completed") → **Request: process request** — creates one or more components / price items by request type [Master process. Internal request processing - create components and price items].

**Price helper functions** (called by the processes above)
- **Calculate effective dates** — effective from/to [Price item: Field calculation helper: Effective dates].
- **Calculate pricing fields** — price and COGS from supplier price and other inputs, by margin calculation method; **3 sub-processes, one per calculation method** [Price item: Field calculation helper: Pricing fields].
- **Adjust supplier price inputs** — e.g. clone a supplier price given for one region when the vendor has the same supplier in both [New price / Req. comp-t. Field calc helper: clone distributor price].

**COGS, current GM, max discount**
- Triggers: bulk COGS re-calc (FX rates, component-group or component pricing params), "Bulk-update COGS & calc metrics" button, a price created, supplier prices changed → **Price: update COGS-related fields** (bulk: one run per price item) [Price item. Field updates: COGS-related fields] → **Price: update current GM, max discount %** [Price item. Field auto-filling: current margin, max discount].

**Current price of a component**
- Price item added or modified → **Component. Set current price**: makes it current if its dates are current, archives the old one [Component. Set current price item and/or update effective dates: on price item modified / added].
- Daily schedule → **Component. Set current price (daily)**: switches to the new price on its "Effective from" date and archives the old one [Component. Set current price item: daily sync].
