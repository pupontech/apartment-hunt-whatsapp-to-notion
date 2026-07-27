# Notion API Integration & Payload Reference Guide

This reference outlines how to create and update records in a Notion Apartment Hunting database using the official Notion REST API (`v1`).

---

## 1. Authentication & Base Request Setup

- **Base URL**: `https://api.notion.com/v1`
- **Headers**:
  ```http
  Authorization: Bearer ntn_YOUR_INTEGRATION_TOKEN
  Notion-Version: 2022-06-28
  Content-Type: application/json
  ```

---

## 2. Recommended Database Schema Setup

To support all extracted fields, configure your Notion database with the following property names and types:

| Property Name in Notion | Notion Property Type | Purpose / Values |
|---|---|---|
| **Listing Name** | `title` | Main title (e.g. `Oakwood Heights 2BDR`) |
| **Address** | `rich_text` | Full physical address |
| **Rent (USD)** | `number` | Numerical rent amount per month (e.g., `2450`) |
| **Bedrooms** | `rich_text` or `select` | `1`, `2`, `3`, `Studio` |
| **Bathrooms** | `number` | Bath count (e.g. `1.5`) |
| **Available Date** | `date` | Move-in date (`YYYY-MM-DD`) |
| **Status** | `select` | `New`, `Contacted`, `Viewing Scheduled`, `Applied`, `Rejected` |
| **Contact Name** | `rich_text` | Landlord/Agent name |
| **Contact Phone** | `phone_number` or `rich_text` | Phone number |
| **Listing URL** | `url` | Link to web listing |
| **Pros** | `multi_select` or `rich_text` | List of advantages |
| **Cons** | `multi_select` or `rich_text` | List of disadvantages |
| **Notes** | `rich_text` | General comments / chat context |

---

## 3. Creating a Page (POST /v1/pages)

```json
POST https://api.notion.com/v1/pages
Header: Authorization: Bearer ntn_...
Header: Notion-Version: 2022-06-28
Header: Content-Type: application/json

{
  "parent": { "database_id": "YOUR_DATABASE_ID_HERE" },
  "properties": {
    "Listing Name": {
      "title": [
        { "text": { "content": "Oakwood Heights 2BDR" } }
      ]
    },
    "Address": {
      "rich_text": [
        { "text": { "content": "742 Evergreen Terrace, Apt 4B" } }
      ]
    },
    "Rent (USD)": {
      "number": 2450
    },
    "Bedrooms": {
      "select": { "name": "2" }
    },
    "Bathrooms": {
      "number": 1.5
    },
    "Available Date": {
      "date": { "start": "2026-09-01" }
    },
    "Status": {
      "select": { "name": "Viewing Scheduled" }
    },
    "Contact Name": {
      "rich_text": [
        { "text": { "content": "Jordan Lee" } }
      ]
    },
    "Contact Phone": {
      "phone_number": "+1-555-0142"
    },
    "Listing URL": {
      "url": "https://example.com/listings/apt-742"
    },
    "Pros": {
      "rich_text": [
        { "text": { "content": "Balcony, In-unit laundry, Pets allowed" } }
      ]
    },
    "Cons": {
      "rich_text": [
        { "text": { "content": "Street parking only, 3rd floor walkup" } }
      ]
    },
    "Notes": {
      "rich_text": [
        { "text": { "content": "Utilities not included ($150 est/mo). Viewing scheduled for Tuesday 5 PM." } }
      ]
    }
  }
}
```

---

## 4. Updating an Existing Page (PATCH /v1/pages/{page_id})

To update an existing listing when new information (status change, rent reduction, new viewing time) is posted in chat:

```json
PATCH https://api.notion.com/v1/pages/PAGE_ID_TO_UPDATE

{
  "properties": {
    "Status": {
      "select": { "name": "Applied" }
    },
    "Notes": {
      "rich_text": [
        { "text": { "content": "Application submitted on 2026-08-16. Waiting for approval." } }
      ]
    }
  }
}
```

---

## 5. Querying Database for Deduplication (POST /v1/databases/{database_id}/query)

To check if a listing already exists before creating it:

```json
POST https://api.notion.com/v1/databases/YOUR_DATABASE_ID_HERE/query

{
  "filter": {
    "or": [
      {
        "property": "Listing URL",
        "url": {
          "equals": "https://example.com/listings/apt-742"
        }
      },
      {
        "property": "Address",
        "rich_text": {
          "contains": "742 Evergreen Terrace"
        }
      }
    ]
  }
}
```

---

## 6. Error Handling Strategy

- **HTTP 429 (Rate Limited)**: Implement exponential backoff (wait 1s, 2s, 4s).
- **HTTP 400 (Bad Request / Missing Property)**: Verify property names match Notion database column names exactly.
- **HTTP 401 / 403 (Unauthorized)**: Verify the integration token and ensure the database has been explicitly shared with the Integration user in Notion UI.
