# WhatsApp Export Format Reference Guide

This reference details how WhatsApp exports chat logs across different operating systems (iOS and Android) and locale settings, providing regex rules and edge-case handling instructions for extraction agents.

---

## 1. Export Formats by Operating System

### iOS Export Format
- **Timestamp Style**: Enclosed in square brackets `[...]`.
- **24-hour format**: `[DD/MM/YY, HH:MM:SS] Sender: Message`
  - Example: `[14/08/26, 09:15:22] Alex Taylor: Hey everyone, found a 2BDR on Grand Ave!`
- **12-hour format**: `[MM/DD/YY, HH:MM:SS AM/PM] Sender: Message`
  - Example: `[08/14/26, 9:15:22 AM] Morgan Chen: Looks great! How much is rent?`

### Android Export Format
- **Timestamp Style**: Unbracketed date/time followed by hyphen `-`.
- **24-hour format**: `DD/MM/YYYY, HH:MM - Sender: Message`
  - Example: `14/08/2026, 09:15 - Alex Taylor: Hey everyone, found a 2BDR on Grand Ave!`
- **12-hour format**: `MM/DD/YY, HH:MM am/pm - Sender: Message`
  - Example: `08/14/26, 9:15 am - Sam Rivera: Is utilities included?`

---

## 2. Special Line Types & Edge Cases

### Multi-Line Messages
WhatsApp exports wrap multi-line text onto subsequent lines without a timestamp header.
**Parsing Rule**: Any line that does NOT begin with a valid timestamp regex belongs to the previous message content.

```text
[14/08/26, 10:00:15] Alex Taylor: Check out this place:
742 Evergreen Terrace, Apt 4B
Rent: $2,450/mo
Available: Sept 1st
Contact: Jordan Lee (+1-555-0142)
```

### System Messages & Attachment Omissions
Ignore or flag non-content system lines during extraction:
- `Messages and calls are end-to-end encrypted.`
- `<Media omitted>` or `image omitted`
- `[14/08/26, 10:05:00] Sam Rivera attached a location pin.`

---

## 3. Extracting Key Apartment Attributes via Regex Patterns

| Attribute | Recommended Regex Pattern | Example Matches |
|---|---|---|
| **Price / Rent** | `(?:\\$&#163;&#8364;)\s?\d{1,3}(?:,\d{3})*(?:\.\d{2})?(?:\s?/\s?(?:mo\|month\|pcm))?` | `$2,450/mo`, `€1,800`, `£1,500 pcm` |
| **Bedrooms** | `\b(\d+&#124;studio)\s*(?:bdr\|bed\|bedroom\|br)s?\b` | `2 bdr`, `1 bed`, `Studio` |
| **Bathrooms** | `\b(\d+(?:\.\d+)?)\s*(?:ba\|bath\|bathroom)s?\b` | `1.5 bath`, `2 ba` |
| **Listing URLs** | `https?://[^\s><"']+` | `https://example.com/listing/742` |
| **Phone Numbers** | `(?:\+?\d{1,3}[-.\s]?)?\(?\d{3}\)?[-.\s]?\d{3}[-.\s]?\d{4}` | `+1-555-0142`, `(555) 019-8765` |
| **Move-in Date** | `\b(?:available\|move-in\|start)\s*:?\s*([A-Za-z]+\s+\d{1,2}(?:st\|nd\|rd\|th)?&#124;\d{1,2}/\d{1,2}/\d{2,4})\b` | `Sept 1st`, `09/01/2026` |

---

## 4. Multi-Message Thread Context Aggregation

Often, apartment details are spread across multiple consecutive chat messages:
1. Sender A posts a link (`https://example.com/listing/101`).
2. Sender B asks about price or location.
3. Sender A posts landlord details and schedule (`Called Jordan at +1-555-0142, viewing setup for Tuesday 5 PM`).

**Agent Processing Rule**: Buffer and group chat messages by link or address context within a 30-minute sliding window to synthesize a single listing record.
