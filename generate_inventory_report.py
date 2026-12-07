#!/usr/bin/env python3
"""Generate a simple text report from a home inventory JSON file.

Reads inventory.json and outputs a human-readable summary.
No external services, no API keys - purely local processing.

Usage:
    python3 generate_inventory_report.py inventory.json
    python3 generate_inventory_report.py inventory.json > report.txt
"""

import json
import sys
from pathlib import Path


def load_inventory(inventory_path):
    """Load inventory from JSON file (one JSON object per line)."""
    path = Path(inventory_path)
    if not path.exists():
        print(f"Inventory file {inventory_path} not found.", file=sys.stderr)
        sys.exit(1)
    
    items = []
    with open(path, "r") as f:
        for line in f:
            line = line.strip()
            if not line:
                continue
            try:
                items.append(json.loads(line))
            except json.JSONDecodeError as e:
                print(f"Warning: Could not parse line: {line[:50]}... ({e})", file=sys.stderr)
                continue
    return items


def generate_report(items):
    """Generate a text report from inventory items."""
    if not items:
        return "No items in inventory."
    
    # Basic statistics
    total = len(items)
    
    # Group by room
    rooms = {}
    for item in items:
        room = item.get("room", "unknown")
        rooms[room] = rooms.get(room, 0) + 1
    
    # Count items with various fields
    with_dates = sum(1 for i in items if i.get("date_acquired"))
    with_notes = sum(1 for i in items if i.get("notes"))
    
    lines = []
    lines.append("=" * 50)
    lines.append("HOME INVENTORY REPORT")
    lines.append("=" * 50)
    lines.append("")
    lines.append(f"Total items: {total}")
    lines.append(f"Items with acquisition date: {with_dates}")
    lines.append(f"Items with notes: {with_notes}")
    lines.append("")
    lines.append("Items by room:")
    for room, count in sorted(rooms.items()):
        lines.append(f"  {room}: {count}")
    lines.append("")
    
    # List items by room
    lines.append("Detailed inventory:")
    lines.append("-" * 50)
    
    for item in items:
        name = item.get("item", "unknown")
        room = item.get("room", "unknown")
        date = item.get("date_acquired", "")
        notes = item.get("notes", "")
        parts = [f"{name} (in {room})"]
        if date:
            parts.append(f"acquired {date}")
        if notes:
            parts.append(notes)
        lines.append("  " + " | ".join(parts))
    
    lines.append("-" * 50)
    lines.append("")
    lines.append("End of report.")
    
    return "\n".join(lines)


def main():
    if len(sys.argv) < 2:
        print("Usage: python3 generate_inventory_report.py <inventory.json>", file=sys.stderr)
        sys.exit(1)
    
    inventory_path = sys.argv[1]
    items = load_inventory(inventory_path)
    report = generate_report(items)
    print(report)


if __name__ == "__main__":
    main()
