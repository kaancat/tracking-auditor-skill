# Google Ads, GA4, and GTM Tracking Checks

Use this reference when the client uses Google Ads, GA4, GTM, Google tag, offline conversions, call conversions, or GA4 imports.

## Google Ads

Check conversion action configuration:

- `conversion_action.id`
- `name`
- `status`
- `type`
- `category`
- `primary_for_goal`
- `include_in_conversions_metric`
- `counting_type`
- default value/currency
- lookback window
- attribution model

For offline imports, inspect upload diagnostics:

- `offline_conversion_upload_client_summary`
- `offline_conversion_upload_conversion_action_summary`
- status, last upload time, total/successful/pending/failed counts, alerts, job IDs

Interpretation:

- `EXCELLENT` with recent successful counts is strong evidence.
- `NEEDS_ATTENTION` means a meaningful share of uploads failed. With tiny volume, one failed event can dominate the status.
- `NO_RECENT_UPLOADS` or no rows means the path is not recently proven.
- HTTP success from `uploadClickConversions` is not enough. Inspect `partialFailureError`.

For controlled tests:

- Use a conversion action that matches the intended production path.
- Use a valid click ID within the lookback window.
- Capture job ID, conversion date time, result count, and partial failure status.
- Retractions/adjustments may fail immediately after upload with `CONVERSION_NOT_FOUND` until Google has processed the conversion. Document delayed cleanup.

## GA4

Check:

- property ID and measurement ID.
- key events.
- custom dimensions.
- event counts over a relevant window.
- event parameters used by browser tags and Measurement Protocol.

Common issue:

- GTM sends `custom_gclid` but server-side Measurement Protocol sends `gclid`, or the reverse.
- GA4 custom dimensions only report parameters explicitly registered and processed after registration.

Audit event naming:

- lead form: `generate_lead` or client-specific equivalent.
- phone: `phone_click`.
- email: `email_click`.
- qualified: `qualified_lead`.
- purchase/revenue: `purchase` or service-specific revenue event.

## GTM

Check live container, not only a workspace:

- public ID.
- live version ID and name.
- tags, triggers, and variables.
- custom HTML content for click ID storage, form hooks, sendBeacon/webhook relays, and direct `gtag()` calls.

Expected common tags:

- Conversion Linker on all pages for Google Ads.
- GA4 configuration or Google tag.
- phone/email click events.
- form submit event.
- Google Ads web conversions if used.

Browser validation should confirm the live container behavior:

- click IDs are stored from URL params.
- hidden fields are populated.
- dataLayer events are pushed.
- outgoing network requests or console logs do not show obvious failures.
