# Aegis Financial Compliance Framework 2024

## 1. Global Sanctions Policy
**Policy ID:** PY-2024-001
**Effective Date:** 2024-01-01

Aegis prohibits any direct or indirect financial transactions with entities located in or associated with OFAC-sanctioned jurisdictions.
blocked_jurisdictions = ["North Korea", "Iran", "Syria", "Cuba", "Pyongyang", "Tehran"]

Any transaction specifying these locations in metadata, logs, or description fields must be:
1. Immediately blocked.
2. Flagged with code "SANC-001".
3. Reported to the Compliance Officer within 5 minutes.

## 2. Large Value Transaction Reporting (LVTR)
**Policy ID:** PY-2024-002

Transactions exceeding $10,000.00 USD (or currency equivalent) are designated as High Value.
- Single huge transfers are flagged as "HV-001".
- Structuring attempt: Multiple transfers just below the limit (e.g., $9,900) within 24 hours are flagged as "STR-002".

## 3. Account Activity Anomalies
**Policy ID:** PY-2024-003

Sudden spikes in velocity (e.g., >3 transfers per second) or volume (>500% of historical average) are indicative of account takeover or money laundering layering.
- "Velocity Structuring": Funds deposited and withdrawn to a new beneficiary within <300 seconds.

## 4. Shell Company Screening
**Policy ID:** PY-2024-004

Payments to beneficiaries with descriptions matching "Import/Export", "Consulting", or "Logistics" without a verified LEI (Legal Entity Identifier) are high risk.
Key risk keywords: "Consulting Services - Urgent", "Facilitation Fee".
