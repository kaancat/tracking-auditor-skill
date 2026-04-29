# Controlled Tracking Tests

Use controlled tests only when configuration and historical data cannot prove a path.

## Before Testing

Confirm:

- the user asked to run the live test or clearly approved it.
- the test will not send real personal data.
- the test record can be identified later.
- the test can be cleaned up or excluded from reporting.
- the relevant ad platform supports retraction/cleanup if a conversion is created.

## Test Record Labels

Use obvious labels:

- name: `TRACKING AUDIT TEST IGNORE`
- source: `Tracking Audit Test`
- tags: `tracking-audit-test`, platform-specific test tags.
- email domain: use a safe synthetic address, not a real inbox, unless the user provides one.

## Paid/Qualified Offline Test Pattern

1. Create or identify a test lead record.
2. Add the required attribution ID field.
3. Apply the real conversion trigger, such as `betalt`, `paid`, won stage, or booked status.
4. Poll the automation execution.
5. Inspect gates:
   - is qualified?
   - has attribution?
   - not blocked as Meta/non-Google if relevant?
6. Inspect ad upload response:
   - job ID.
   - result count.
   - conversion action.
   - conversion date time.
   - `partialFailureError`.
7. Run cleanup or document delayed cleanup.

## Cleanup

Cleanup can include:

- remove test tag/status.
- delete synthetic contact/record, if deletion is approved.
- retract offline conversion, if the platform supports it.
- add report note that the test record must be excluded.

Important:

- Google Ads conversion adjustments can fail immediately after a successful upload with `CONVERSION_NOT_FOUND` until the conversion is processed. Retry later and document this status.
- Deleting local/cloud records requires action-time confirmation unless the user already specifically approved deletion/cleanup.

