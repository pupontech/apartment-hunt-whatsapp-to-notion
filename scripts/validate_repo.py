#!/usr/bin/env python3
"""
validate_repo.py - Repository structure, frontmatter, and synthetic data validator.

Usage:
    python scripts/validate_repo.py
"""

import sys
import os
import re
import csv
from pathlib import Path

# Required repository files relative to repository root
REQUIRED_FILES = [
    "README.md",
    "LICENSE",
    "skills/apartment-hunt-whatsapp-to-notion/SKILL.md",
    ".claude/skills/apartment-hunt-whatsapp-to-notion/SKILL.md",
    "CLAUDE.md",
    "references/whatsapp-export-format.md",
    "references/notion-api-guide.md",
    "references/dedup-and-schema.md",
    "examples/example-chat.txt",
    "examples/example-tracker.csv",
    "scripts/validate_repo.py",
    ".github/workflows/validate.yml"
]

EXPECTED_CSV_HEADERS = [
    "Listing Name", "Address", "Rent (USD)", "Bedrooms", "Bathrooms",
    "Available Date", "Contact Name", "Contact Phone", "Listing URL",
    "Status", "Pros", "Cons", "Notes"
]

def check_file_existence(repo_root: Path) -> list:
    errors = []
    print("🔍 Checking required files...")
    for rel_path in REQUIRED_FILES:
        full_path = repo_root / rel_path
        if not full_path.exists():
            errors.append(f"Missing required file: {rel_path}")
        else:
            print(f"  ✓ Found {rel_path}")
    return errors

def validate_skill_frontmatter(file_path: Path) -> list:
    errors = []
    rel_path = file_path.name
    print(f"🔍 Validating YAML frontmatter in {file_path}...")
    content = file_path.read_text(encoding="utf-8")
    
    frontmatter_match = re.match(r"^---\s*\n(.*?)\n---\s*\n", content, re.DOTALL)
    if not frontmatter_match:
        errors.append(f"{file_path}: Missing or malformed YAML frontmatter delimiters ('---')")
        return errors

    yaml_text = frontmatter_match.group(1)
    if "name:" not in yaml_text:
        errors.append(f"{file_path}: Frontmatter missing required field 'name'")
    if "description:" not in yaml_text:
        errors.append(f"{file_path}: Frontmatter missing required field 'description'")
        
    print(f"  ✓ Valid YAML frontmatter in {file_path}")
    return errors

def validate_csv_example(file_path: Path) -> list:
    errors = []
    print(f"🔍 Validating CSV schema in {file_path}...")
    try:
        with open(file_path, "r", encoding="utf-8") as f:
            reader = csv.reader(f)
            headers = next(reader, None)
            if headers != EXPECTED_CSV_HEADERS:
                errors.append(f"{file_path}: CSV headers mismatch.\n  Expected: {EXPECTED_CSV_HEADERS}\n  Got: {headers}")
            rows = list(reader)
            if len(rows) == 0:
                errors.append(f"{file_path}: CSV file has no data rows")
            else:
                print(f"  ✓ CSV format valid with {len(rows)} data rows")
    except Exception as e:
        errors.append(f"{file_path}: Failed to parse CSV: {e}")
    return errors

def validate_synthetic_phone_numbers(repo_root: Path) -> list:
    errors = []
    print("🔍 Checking for privacy compliance & synthetic phone numbers...")
    # Regex matching international / standard phone number formats
    phone_pattern = re.compile(r'(?:\+?\d{1,3}[-.\s]?)?\(?\d{3}\)?[-.\s]?\d{3}[-.\s]?\d{4}')

    scan_dirs = ["examples", "references", "skills", ".claude"]
    for scan_dir in scan_dirs:
        dir_path = repo_root / scan_dir
        if not dir_path.exists():
            continue
        for path in dir_path.rglob("*"):
            if path.is_file() and path.suffix in [".txt", ".csv", ".md"]:
                content = path.read_text(encoding="utf-8")
                matches = phone_pattern.findall(content)
                for match in matches:
                    # Clean digits
                    digits = re.sub(r'\D', '', match)
                    if len(digits) >= 10:
                        # Synthetic test number constraint: must contain 555
                        if "555" not in match:
                            errors.append(
                                f"Potential non-synthetic phone number detected in {path.relative_to(repo_root)}: '{match}'."
                                " All phone numbers in examples/docs must be synthetic (e.g. 555-01XX)."
                            )
    if not errors:
        print("  ✓ All detected phone numbers conform to synthetic test ranges (555)")
    return errors

def main():
    repo_root = Path(__file__).resolve().parent.parent
    print(f"Starting repository validation for: {repo_root}\n")

    errors = []
    errors.extend(check_file_existence(repo_root))

    # Validate frontmatter in both SKILL.md locations
    skill_1 = repo_root / "skills/apartment-hunt-whatsapp-to-notion/SKILL.md"
    skill_2 = repo_root / ".claude/skills/apartment-hunt-whatsapp-to-notion/SKILL.md"
    if skill_1.exists():
        errors.extend(validate_skill_frontmatter(skill_1))
    if skill_2.exists():
        errors.extend(validate_skill_frontmatter(skill_2))

    # Validate CSV sample
    csv_file = repo_root / "examples/example-tracker.csv"
    if csv_file.exists():
        errors.extend(validate_csv_example(csv_file))

    # Validate synthetic data phone numbers
    errors.extend(validate_synthetic_phone_numbers(repo_root))

    print("\n" + "=" * 50)
    if errors:
        print("❌ VALIDATION FAILED with the following errors:")
        for err in errors:
            print(f"  - {err}")
        sys.exit(1)
    else:
        print("✅ VALIDATION SUCCESSFUL: All checks passed!")
        sys.exit(0)

if __name__ == "__main__":
    main()
