# Automation and Webhook Checks

Use this reference when the client uses n8n, Make, Zapier, native CRM workflows, webhooks, server-side code, or custom middleware.

## Map the Workflow

For each path, identify:

- trigger source.
- webhook URL/path.
- normalize/enrichment nodes.
- gates/filters.
- external API write nodes.
- retry/error behavior.
- final status or storage node.

Classify nodes by role:

- intake webhook.
- normalization.
- attribution lookup.
- qualification gate.
- ad platform upload.
- analytics event.
- CRM writeback.
- cleanup/retry.

## Execution Evidence

Do not rely only on workflow active/published status. Inspect recent executions:

- recent success/error counts.
- first node executed.
- last node executed.
- failed node and error message.
- whether the conversion upload node ran.
- whether upload node response contained partial failures.

Useful finding patterns:

- Form path uploads to Ads successfully, then fails later in CRM opportunity creation. Tracking may be okay while CRM status is noisy.
- HTTP request returns 200 but API response contains `partialFailureError`.
- A workflow stores conversion datetime even after a failed upload.
- A guard blocks Meta leads from Google Ads uploads, intentionally.
- A trigger never fires because the CRM workflow is stale, unpublished, or uses an old stage/tag.

## n8n Notes

Check:

- workflow ID/name/active status.
- node count and updated timestamp.
- webhook node paths.
- HTTP Request node bodies.
- Code node normalization logic.
- IF node conditions.
- `onError` behavior.

Common n8n body issue:

- HTTP Request JSON body with unquoted expressions such as `$json.firstName` inside JSON can fail with "JSON parameter needs to be valid JSON." Use quoted moustache expressions or build the object in a Code node.

## Make/Zapier

Check equivalent concepts:

- trigger history.
- filtered routes.
- module errors.
- replay/retry settings.
- webhook payload shape.
- API module response body.

## Native CRM Workflows

Check:

- workflow status/published state.
- trigger conditions.
- custom data sent with webhook.
- whether tags/stages are exact or contains-match.
- whether old contacts re-enter the workflow when re-tagged.

