# CRM and Lead Store Checks

Use this reference when the client stores leads in GoHighLevel, Airtable, HubSpot, Sheets, Shopify, a database, or another lead store.

## Core Questions

- Where does a lead record first land?
- Which field stores the source?
- Which fields store attribution IDs?
- Which tag/status/stage means qualified, paid, won, booked, or converted?
- Which timestamp is used for conversion time?
- What happens if the record is updated instead of created?
- Are test records excluded from reporting?

## GoHighLevel

Check:

- location ID and timezone/currency.
- workflows list and published status.
- custom fields for `gclid`, `fbclid`, qualified conversion datetime, revenue, source, or campaign.
- pipeline ID, stage IDs, and qualified/paid trigger semantics.
- contact tags such as `website-lead`, `meta-lead`, `betalt`, `tracking-audit-test`.
- recent contacts by source and by attribution field presence.

Important distinction:

- A GHL workflow being published does not prove it fired recently.
- A contact having `betalt` does not prove Google Ads can receive it. It needs a valid stored Google click ID unless enhanced-conversion-only uploads are intentionally supported.

## Airtable

Check:

- base/table IDs and schema.
- fields for source, campaign, click IDs, lead status, qualified status, paid status, timestamp, and revenue.
- automation scripts or webhook destinations.
- whether records are appended, updated, or deduplicated.

Audit:

- recent records with attribution IDs.
- paid/qualified records with and without IDs.
- status-change timestamp versus record-created timestamp.
- linked tables that may hide the actual conversion marker.

## Other CRMs or Databases

Map the same concepts:

- lead identifier.
- person/contact identifier.
- opportunity/deal identifier.
- attribution fields.
- lifecycle status.
- revenue/value.
- trigger timestamp.

Do not assume the CRM stage is the conversion. Some clients use tags, checkbox fields, payment events, or booked appointments.

