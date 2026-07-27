# CLAUDE.md - Development & Contribution Guidelines

This repository provides the `apartment-hunt-whatsapp-to-notion` skill for extracting apartment listings from WhatsApp export files and populating a Notion database.

---

## 🚀 Commands

- **Validate Repository & Synthetic Data**:
  ```bash
  python scripts/validate_repo.py
  ```

---

## 🔒 Privacy & Data Safety Rules

1. **Synthetic Data Mandate**:
   - NEVER commit real user chat logs, real phone numbers, real personal email addresses, or real private home addresses.
   - All phone numbers used in examples, documentation, or tests MUST use North American fictional ranges (e.g. `+1-555-0100` through `+1-555-0199`).
   - Addresses MUST use generic fictional names (e.g. `742 Evergreen Terrace`, `100 Fictional Plaza`).
   - Names MUST be fictional (e.g. `Alex Taylor`, `Jordan Lee`, `Sam Rivera`).

2. **Validation Integrity**:
   - The script `scripts/validate_repo.py` enforces structure compliance, valid YAML frontmatter in `SKILL.md` files, CSV column header validation, and phone number safety checks.
   - Always run `python scripts/validate_repo.py` before submitting changes or committing.

---

## 📁 Repository Structure & Key Files

- `skills/apartment-hunt-whatsapp-to-notion/SKILL.md`: Standard Antigravity Skill definition.
- `.claude/skills/apartment-hunt-whatsapp-to-notion/SKILL.md`: Claude Code format Skill definition.
- `references/whatsapp-export-format.md`: Technical reference for parsing iOS and Android WhatsApp `.txt` exports.
- `references/notion-api-guide.md`: Notion REST API payload formatting guide and database schema setup.
- `references/dedup-and-schema.md`: Deduplication algorithm and entity-to-Notion field mapping guide.
- `examples/example-chat.txt`: Sample synthetic chat log.
- `examples/example-tracker.csv`: Extracted structured tabular output matching `example-chat.txt`.
- `scripts/validate_repo.py`: Repository structure and safety validator script.
- `.github/workflows/validate.yml`: GitHub Actions CI pipeline.
