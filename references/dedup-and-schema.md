# Deduplication Logic & Schema Field Mapping Reference

This document details the precise normalization algorithms, deduplication rules, and schema field mappings used when processing WhatsApp chat logs into structured tabular datasets and Notion database rows.

---

## 1. Schema Field Mapping

| Extracted Field | Field Type | CSV Column Header | Notion Property Name | Notion Property Type | Example Value |
|---|---|---|---|---|---|
| `title` | String | `Listing Name` | `Listing Name` | `title` | `Oakwood Heights 2BDR` |
| `address` | String | `Address` | `Address` | `rich_text` | `742 Evergreen Terrace, Apt 4B` |
| `rent` | Integer | `Rent (USD)` | `Rent (USD)` | `number` | `2450` |
| `bedrooms` | String | `Bedrooms` | `Bedrooms` | `select` or `rich_text` | `2` |
| `bathrooms` | Float | `Bathrooms` | `Bathrooms` | `number` | `1.5` |
| `available_date` | ISO Date | `Available Date` | `Available Date` | `date` | `2026-09-01` |
| `contact_name` | String | `Contact Name` | `Contact Name` | `rich_text` | `Jordan Lee` |
| `contact_phone` | String | `Contact Phone` | `Contact Phone` | `phone_number` | `+1-555-0142` |
| `listing_url` | URL | `Listing URL` | `Listing URL` | `url` | `https://example.com/listings/apt-742` |
| `status` | Enum | `Status` | `Status` | `select` | `Viewing Scheduled` |
| `pros` | String | `Pros` | `Pros` | `rich_text` | `Balcony, In-unit laundry` |
| `cons` | String | `Cons` | `Cons` | `rich_text` | `Street parking only` |
| `notes` | String | `Notes` | `Notes` | `rich_text` | `Water included. Gas extra.` |

---

## 2. Address & URL Normalization Rules

To accurately detect when two chat messages refer to the same physical property, normalize string inputs before comparison.

### Address Normalization Steps:
1. **Lowercase**: Convert string to lower case (`"742 Evergreen Terrace, Apt 4B"` $\rightarrow$ `"742 evergreen terrace, apt 4b"`).
2. **Abbreviation Standardization**: Replace common street abbreviations:
   - `st.`, `st` $\rightarrow$ `street`
   - `ave.`, `ave` $\rightarrow$ `avenue`
   - `rd.`, `rd` $\rightarrow$ `road`
   - `blvd.`, `blvd` $\rightarrow$ `boulevard`
   - `apt`, `apt.`, `#` $\rightarrow$ `unit`
3. **Punctuation & Extra Whitespace**: Remove commas, periods, hyphens, and condense multiple whitespace characters to a single space.
4. **Normalized Result**: `"742 evergreen terrace unit 4b"`.

### URL Normalization Steps:
1. Strip tracking query parameters (`utm_source`, `utm_medium`, `ref`, `fbclid`, `gclid`).
2. Convert hostname to lowercase and strip trailing slashes.
3. Example:
   - Input: `https://EXAMPLE.com/listings/apt-742/?utm_source=whatsapp&ref=share`
   - Normalized Output: `https://example.com/listings/apt-742`

---

## 3. Deduplication Algorithm

When a new listing entity is extracted from chat text:

```
[ New Extracted Listing ]
           │
           ▼
 Does Normalized URL match an existing record?
     ├── YES ──> Update Existing Record (Merge Fields)
     └── NO  ──> Does Normalized Address match an existing record?
                     ├── YES ──> Update Existing Record (Merge Fields)
                     └── NO  ──> Insert New Record
```

---

## 4. Record Merging Strategy

When an existing listing match is found:
- **Rent / Available Date / Status**: Overwrite with the latest value mentioned in the most recent chat timestamp.
- **Notes**: Append new context comments with timestamp attribution (e.g. `"[08/15 14:20 Sam]: Landlord lowered rent to $2400"`).
- **Pros / Cons**: Merge unique comma-separated lists without duplicating existing bullets.
- **Contact Phone / Name**: Fill in if previously blank; preserve existing unless explicitly updated in chat.
