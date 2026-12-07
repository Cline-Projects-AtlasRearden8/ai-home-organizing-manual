#!/usr/bin/env python3
"""Generate an insurance-focused report from home inventory.

Reads inventory.json and produces a summary suitable for insurance
discussion or rider determination. Pure local processing, no API keys.

Usage:
    python3 generate_insurance_report.py inventory.json
    python3 generate_insurance_report.py inventory.json > insurance_summary.json
"""

import json
import sys
from pathlib import Path


def load_inventory(inventory_path):
    """Load inventory from JSON lines file."""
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
            except json.JSONDecodeError:
                continue
    return items


def estimate_value(item):
    """Try to extract or estimate a value for insurance purposes."""
    # Check for explicit value fields
    for key in ("purchase_price", "current_value", "appraised_value", "estimated_value"):
        if item.get(key):
            return item[key]
    
    # If we have notes mentioning a value, try to extract
    notes = item.get("notes", "")
    # Very rough heuristic - look for dollar amounts
    import re
    amounts = re.findall(r'\$?(\d{1,3}(?:,\d{3})*(?:\.\d{2})?)', notes)
    if amounts:
        try:
            return float(amounts[0].replace(",", ""))
        except ValueError:
            pass
    
    return None


def generate_insurance_report(items):
    """Generate insurance-focused summary."""
    if not items:
        return "No items in inventory to generate report from."
    
    total_items = len(items)
    
    # Categorize items
    categories = {
        "electronics": [],
        "appliances": [],
        "jewelry": [],
        "furniture": [],
        "other": []
    }
    
    high_value_items = []
    total_estimated = 0
    
    for item in items:
        name = item.get("item", "").lower()
        notes = item.get("notes", "").lower()
        value = estimate_value(item)
        
        # Simple categorization based on item name
        if any(word in name for word in ["computer", "laptop", "phone", "tablet", "tv", "camera"]):
            categories["electronics"].append(item)
        elif any(word in name for word in ["vacuum", "washer", "dryer", "refrigerator", "stove", "microwave"]):
            categories["appliances"].append(item)
        elif any(word in name for word in ["ring", "necklace", "bracelet", "watch", "earrings", "gold", "diamond"]):
            categories["jewelry"].append(item)
        elif any(word in name for word in ["couch", "chair", "bed", "mattress", "table", "desk"]):
            categories["furniture"].append(item)
        else:
            categories["other"].append(item)
        
        if value:
            total_estimated += value
            if value > 500:  # arbitrary threshold for "high value"
                high_value_items.append((item, value))
    
    # Sort high value by value descending
    high_value_items.sort(key=lambda x: x[1], reverse=True)
    
    lines = []
    lines.append("=" * 50)
    lines.append("INSURANCE SUMMARY REPORT")
    lines.append("=" * 50)
    lines.append("")
    lines.append(f"Total inventoried items: {total_items}")
    lines.append(f"Estimated total value: ${total_estimated:,.2f}")
    lines.append("")
    
    lines.append("HIGH-VALUE ITEMS (likely need riders):")
    lines.append("-" * 50)
    for item, value in high_value_items[:10]:  # Top 10
        name = item.get("item", "unknown")
        room = item.get("room", "")
        serial = item.get("serial_number", "")
        lines.append(f"  - {name}")
        if room:
            lines.append(f"    Room: {room}")
        if serial:
            lines.append(f"    Serial: {serial}")
        lines.append(f"    Estimated value: ${value:,.2f}")
        lines.append("")
    
    lines.append("BY-ROOM BREAKDOWN:")
    lines.append("-" * 50)
    for room_name in ["electronics", "appliances", "jewelry", "furniture", "other"]:
        items_in_room = categories[room_name]
        room_label = room_name.upper()
        lines.append(f"  {room_label}: {len(items_in_room)} items")
    
    lines.append("")
    lines.append("RECOMMENDATIONS:")
    lines.append("-" * 50)
    
    if high_value_items:
        lines.append(f"  {len(high_value_items)} items exceed $500 estimated value - consider insurance riders")
    else:
        lines.append("  No items exceed $500 threshold - standard coverage may suffice")
    
    if total_estimated > 0:
        avg_value = total_estimated / total_items
        lines.append(f"  Average item value: ${avg_value:,.2f}")
    
    # Check for items without values
    no_value = sum(1 for i in items if not estimate_value(i))
    if no_value > 0:
        lines.append(f"  {no_value} items lack documented value - consider appraisals")
    
    lines.append("")
    lines.append("End of report.")
    
    return "\n".join(lines)


def main():
    if len(sys.argv) < 2:
        print("Usage: python3 generate_insurance_report.py <inventory.json>", file=sys.stderr)
        sys.exit(1)
    
    inventory_path = sys.argv[1]
    items = load_inventory(inventory_path)
    report = generate_insurance_report(items)
    print(report)


if __name__ == "__main__":
    main()
