# Apartment Hunt: WhatsApp to Notion

[![Validate Repository](https://github.com/example/apartment-hunt-whatsapp-to-notion/actions/workflows/validate.yml/badge.svg)](https://github.com/example/apartment-hunt-whatsapp-to-notion/actions/workflows/validate.yml)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)

An agentic workflow skill for parsing apartment hunting conversations from WhatsApp chat exports and automatically extracting, deduplicating, and syncing structured listing records into a Notion Database.

---

## 📌 Overview

Searching for an apartment with roommates or partners often involves sharing listings, rent details, landlord contacts, viewing schedules, and notes inside WhatsApp group chats. Manually transferring these details into a tracker is tedious and error-prone.

This skill equips AI agents (such as Claude or Google Antigravity) to:
1. **Parse raw WhatsApp exported text files** (`_chat.txt` or `.txt` exports from iOS/Android).
2. **Extract structured apartment metadata**: Address, rent/month, bedrooms, bathrooms, available date, landlord/agent contact info, listing URLs, key pros/cons, and current status.
3. **Deduplicate listings**: Smart normalization matching on address and listing URL to prevent duplicate database rows.
4. **Sync directly to Notion**: Upsert pages into a Notion Apartment Tracker database via the official Notion API.

---

## 📁 Repository Structure

```
.
├── .claude/
│   └── skills/
│       └── apartment-hunt-whatsapp-to-notion/
│           └── SKILL.md              # Skill specification (Claude Code format)
├── .github/
│   └── workflows/
│       └── validate.yml              # CI workflow for repository validation
├── skills/
│   └── apartment-hunt-whatsapp-to-notion/
│       └── SKILL.md                  # Skill specification (Standard AGY format)
├── references/
│   ├── whatsapp-export-format.md     # Reference guide for WhatsApp export parsing
│   ├── notion-api-guide.md           # Notion API schema payload & integration setup
│   └── dedup-and-schema.md           # Deduplication logic & field schema mapping
├── examples/
│   ├── example-chat.txt              # Synthetic example WhatsApp exported chat log
│   └── example-tracker.csv           # Extracted tabular dataset output example
├── scripts/
│   └── validate_repo.py              # Repository structure & synthetic data validator
├── CLAUDE.md                         # Guidelines & agent command reference
├── LICENSE                           # MIT License
└── README.md                         # Project documentation
```

---

## 🔒 Privacy & Public Safety Guardrails

- **100% Synthetic Data**: All example chat exports, names, addresses, links, and phone numbers in this repository are fictional.
- **Strict Validation**: The validation script checks for real-world phone number patterns to ensure zero accidental PII disclosure. Phone numbers in test datasets exclusively use reserved fake ranges (e.g., `+1-555-01XX`).

---

## 🛠️ Setup & Usage

### 1. Prerequisites
- **Notion Integration Token**: Create an integration at [Notion Developers](https://www.notion.so/my-integrations) and copy the secret (`ntn_...`).
- **Notion Database ID**: Share your Apartment Hunt tracker database with your integration and note down the 32-character database ID.

### 2. Exporting WhatsApp Chat
1. Open your apartment hunting group chat or chat thread in WhatsApp.
2. Tap the chat title / menu $\rightarrow$ **Export Chat** $\rightarrow$ **Without Media**.
3. Save the `.txt` file locally.

### 3. Running with AI Agent
Instruct your agent:
> "Parse `path/to/my-chat-export.txt` using the `apartment-hunt-whatsapp-to-notion` skill and sync the extracted listings to my Notion database `<NOTION_DATABASE_ID>`."

---

## 🧪 Local Validation

Run the validation suite locally to verify repository integrity and synthetic data compliance:

```bash
python scripts/validate_repo.py
```

---

## 📄 License

Distributed under the [MIT License](LICENSE).
