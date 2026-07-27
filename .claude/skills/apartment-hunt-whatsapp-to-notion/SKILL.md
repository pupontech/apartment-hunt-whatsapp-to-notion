---
name: apartment-hunt-whatsapp-to-notion
description: Extract apartment listings, rent details, locations, contact info, and status from WhatsApp exported chat logs and format/upsert them into a Notion database.
---

# Apartment Hunt: WhatsApp to Notion Skill

## Purpose
This skill provides complete instructions for parsing raw WhatsApp exported chat logs (`.txt`), extracting structured apartment listing records, deduplicating them against existing database entries, and upserting the parsed records into a Notion Apartment Hunting tracker database via the Notion REST API.

---

## Workflow Overview

When invoked by a user with a WhatsApp chat log file and Notion database credentials, perform the following steps in sequence:

```
[ WhatsApp Export Chat Log ]
             │
             ▼
[ Step 1: Text Parsing & Segmenting ]
             │
             ▼
[ Step 2: Entity Extraction & Structuring ]
             │
             ▼
[ Step 3: Deduplication & Conflict Resolution ]
             │
             ▼
[ Step 4: Notion Database Upsert ]
```

---

## Step 1: Parse WhatsApp Export Text

1. Read the input WhatsApp export file (`.txt`).
2. Identify timestamp and sender formats according to [references/whatsapp-export-format.md](../../references/whatsapp-export-format.md):
   - **iOS format**: `[DD/MM/YY, HH:MM:SS] SENDER: Message`
   - **Android format**: `MM/DD/YY, HH:MM - SENDER: Message`
3. Group multi-line messages under their corresponding message header.
4. Filter out system messages (e.g. `Messages and calls are end-to-end encrypted`, `<Media omitted>`).

---

## Step 2: Extract Apartment Data Entities

Extract the following target schema fields from chat threads using regex and semantic understanding:

| Field Name | Description & Parsing Rules | Example |
|---|---|---|
| **Listing Name / Title** | Short descriptive title (Neighborhood or Building name). | `Oakwood Heights 2BDR` |
| **Address** | Street address, unit number, city. | `742 Evergreen Terrace, Apt 4B` |
| **Rent (USD/month)** | Monthly rent numerical value. | `2450` |
| **Bedrooms** | Number of bedrooms (`1`, `2`, `Studio`). | `2` |
| **Bathrooms** | Number of bathrooms. | `1.5` |
| **Available Date** | ISO date (`YYYY-MM-DD`) when move-in is possible. | `2026-09-01` |
| **Contact Name** | Landlord, realtor, or subletter name. | `Jordan Lee` |
| **Contact Phone** | Fictional/synthetic formatted phone number. | `+1-555-0142` |
| **Listing URL** | Link to Zillow, Craigslist, Apartments.com, etc. | `https://example.com/listings/apt-742` |
| **Status** | Current status: `New`, `Contacted`, `Viewing Scheduled`, `Applied`, `Rejected`. | `Viewing Scheduled` |
| **Pros** | Key benefits mentioned in chat. | `Balcony, In-unit laundry, Pets allowed` |
| **Cons** | Key drawbacks mentioned in chat. | `Street parking only, 3rd floor walkup` |
| **Notes** | Chat context summary & reviewer comments. | `Utilities not included ($150 est/mo). Contact via WhatsApp preferred.` |

Refer to [references/dedup-and-schema.md](../../references/dedup-and-schema.md) for precise field types and normalization logic.

---

## Step 3: Deduplication & Conflict Resolution

Before inserting a record into Notion:
1. Normalize the address string (strip punctuation, lower-case street suffixes like `St` $\rightarrow$ `Street`).
2. Query existing entries in Notion by **Listing URL** or **Normalized Address**.
3. If an existing record is found:
   - Perform an **UPDATE (PATCH)** operation to append new notes, update status, or update rent price.
4. If no matching record is found:
   - Perform a **CREATE (POST)** operation.

---

## Step 4: Sync to Notion API

1. Construct the Notion API payload using property mappings described in [references/notion-api-guide.md](../../references/notion-api-guide.md).
2. Issue HTTP requests to the Notion REST API (`https://api.notion.com/v1/pages`).
3. Ensure required headers are present:
   - `Authorization: Bearer <NOTION_TOKEN>`
   - `Notion-Version: 2022-06-28`
   - `Content-Type: application/json`

---

## Privacy & Safety Requirements

- **Synthetic Data Only**: All example files, tests, and documentation must strictly use synthetic/fictional names, numbers, and addresses.
- **Never expose PII**: Do not hardcode real API keys or personal credentials into repository code or logs.
