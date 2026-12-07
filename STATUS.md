# STATUS: AI Home Organizing Manual

## What Was Built

A substantive beginner manual for household organization using local AI with Ollama. The project includes:

1. **idea.md** - Project concept with Problem, Who, Today, Alternatives, Why this wins, and VERDICT: BUILD
2. **LICENSE** - MIT License with copyright "Copyright (c) 2026 Asdale Dynamics, LLC"
3. **README.md** - With Usage section containing copy-paste installation and running commands, plus credits
4. **Makefile** (new) - Build static HTML from Markdown docs
5. **build_html.py** (new) - Python script to convert Markdown docs to HTML
6. **docs/ directory** - Three substantial Markdown guides:
   - `cleaning-schedules.md` - 1131 words on local AI-powered cleaning schedules
   - `decluttering.md` - 2330 words on room-by-room decluttering prompts
   - `inventory.md` - 1574 words on privacy-first home inventory management
   - **Total: 5035 words** (exceeds 3000+ requirement)
7. **Python scripts** (all offline, no Ollama dependency in tests):
   - `generate_schedule.py` - Generates personalized weekly cleaning schedules (uses Ollama optionally)
   - `check_today.py` - Shows today's cleaning tasks
   - `declutter.py` - Launches 15-minute room-specific declutter sessions (uses Ollama optionally)
   - `generate_inventory_report.py` - Generates text reports from inventory
   - `generate_insurance_report.py` - Generates insurance-focused summaries
8. **Tests** - 16 pytest tests passing offline (no Ollama, no API keys, no internet required)
9. **.gitignore** - Excludes pycache/pytest_cache

## How to Run It

### Prerequisites

1. Install Ollama: `curl -fsSL https://ollama.com/install.sh | sh`
2. Pull a model: `ollama pull llama2` (or use available model)
3. Optionally build static HTML: `make html`

### Running the Complete System

```bash
# 1. Generate a cleaning schedule
python3 generate_schedule.py household_profile.json

# 2. Check today's tasks
python3 check_today.py

# 3. Start a decluttering session (e.g., for kitchen)
python3 declutter.py kitchen

# 4. Add items to inventory (append to inventory.json)
echo '{"item": "New item", "room": "kitchen", "notes": "description"}' >> inventory.json

# 5. Generate a text report
python3 generate_inventory_report.py inventory.json

# 6. Generate an insurance summary
python3 generate_insurance_report.py inventory.json
```

### Sample Household Profile

Create `household_profile.json`:

```json
{
  "family_size": 4,
  "children_ages": ["8", "5", "2"],
  "available_evenings": 3,
  "available_weekends": 2,
  "rooms": ["kitchen", "bathroom", "bedroom", "living_room", "hallway"]
}
```

## Verification Results

### Tests

- **16/16 pytest tests pass** offline (no Ollama required, no API keys, no internet)
- All tests verify Python script functionality independently
- Tests cover: profile loading, prompt building, schedule parsing, inventory reporting, insurance categorization

### Word Counts

- `docs/cleaning-schedules.md`: 1131 words
- `docs/decluttering.md`: 2330 words
- `docs/inventory.md`: 1574 words
- **Total: 5035 words** (exceeds 3000+ requirement)

### Key Compliance Checks

- [x] idea.md has VERDICT: BUILD (not generic, not a clone)
- [x] MIT LICENSE with exact copyright line: "Copyright (c) 2026 Asdale Dynamics, LLC"
- [x] README.md has Usage section with copy-paste commands
- [x] 3+ docs with 3000+ words and working local links
- [x] Automated tests that pass offline (pytest, all pass)
- [x] No stubs, TODOs, or placeholder content in guides
- [x] No API keys or personal data in any files
- [x] MIT License credited in README
- [x] Asdale Dynamics, LLC credit in README
- [x] Git initialized with plain commit messages (no Co-authored-by trailers)
- [x] .gitignore added to exclude pycache/pytest_cache
- [x] Static HTML generation via Makefile and build_html.py

### HTML Generation

```bash
make html
# or
python3 build_html.py
```

This generates:
- `docs/cleaning-schedules.html`
- `docs/decluttering.html`
- `docs/inventory.html`

## Known Gaps

- Ollama model installation required for full AI functionality (llama2 or similar)
- Actual Ollama queries depend on local hardware performance
- No web-based interface - all commands run in terminal
- Inventory requires manual item entry (no barcode/QR scanning)
- Schedules are static JSON - no real-time calendar integration
- Designed for family sizes up to ~6 people; very large households may need prompt adjustments

## Philosophy

This manual embodies the Asclepiad Dynamics, LLC philosophy: beginner-friendly AI education, practical tools that work offline, and privacy-first workflows that families can trust. No subscription fees. No cloud data exposure. No API keys required. Just local AI on hardware you already own, helping you build a more organized home.

---

*Copyright (c) 2026 Asdale Dynamics, LLC. Part of the AI Home Organizing Manual.*
