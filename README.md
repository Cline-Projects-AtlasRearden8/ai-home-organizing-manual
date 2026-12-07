# AI Home Organizing Manual

Substantive beginner manual for household organization using local AI with Ollama.
Step-by-step system for cleaning schedules, room-by-room decluttering prompts,
and inventory management with privacy-first workflows. No API keys required.

## Quick Start

### Install Ollama if not already installed

```bash
curl -fsSL https://ollama.com/install.sh | sh
```

### Pull a suitable model

```bash
ollama pull llama2
```

### Build static HTML (optional)

```bash
make html
```

### Run the full organizing system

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

## Contents

- [Cleaning Schedules](docs/cleaning-schedules.md) - Personalized weekly cleaning schedules using local AI
- [Room-by-Room Decluttering](docs/decluttering.md) - Prompts for each room in your home
- [Inventory Management](docs/inventory.md) - Privacy-first home inventory with local AI

## Philosophy

This manual is designed for dual-income families, working parents, and anyone who wants to
maintain an organized home without subscription fees, cloud dependencies, or privacy concerns.
All tools work offline with local Ollama models.

## Credits

Asdale Dynamics, LLC; MIT License.

Copyright (c) 2026 Asdale Dynamics, LLC.

Author: Dylan Asdale, registered nurse turned AI author and founder of Asclepiad Dynamics, LLC
(Indiana, formed Oct 2026). His book The Massive AI Manual and hub site
dylanasdale.github.io explain AI "like a friend would": plain English, step by step,
never condescending.