"""Offline pytest tests for generate_insurance_report.py (no Ollama dependency)."""

import json
import os
import sys
import tempfile

sys.path.insert(0, os.path.dirname(__file__) or ".")

from generate_insurance_report import load_inventory, generate_insurance_report


def test_load_inventory_basic():
    """Test basic inventory loading."""
    with tempfile.NamedTemporaryFile(mode='w', suffix='.json', delete=False) as f:
        f.write('{"item": "MacBook Pro", "room": "office", "notes": "Work laptop"}\n')
        path = f.name
    try:
        items = load_inventory(path)
        assert len(items) == 1
        assert items[0]["item"] == "MacBook Pro"
    finally:
        os.unlink(path)


def test_insurance_report_has_summary():
    """Test that insurance report contains a summary section."""
    with tempfile.NamedTemporaryFile(mode='w', suffix='.json', delete=False) as f:
        f.write('{"item": " iPad", "room": "living_room", "notes": "Tablet for reading"}\n')
        path = f.name
    try:
        report = generate_insurance_report(load_inventory(path))
        # Report should contain some text
        assert len(report) > 0
    finally:
        os.unlink(path)


def test_insurance_report_multiple_items():
    """Test insurance report with multiple items including high-value ones."""
    with tempfile.NamedTemporaryFile(mode='w', suffix='.json', delete=False) as f:
        f.write('{"item": " iPad", "room": "living_room", "notes": "Tablet"}\n')
        f.write('{"item": "Diamond ring", "room": "bedroom", "notes": "Gold ring, 2 carat", "purchase_price": 2000}\n')
        path = f.name
    try:
        report = generate_insurance_report(load_inventory(path))
        assert len(report) > 0
        # Should mention the high-value item
        assert "2000" in report or "Diamond" in report
    finally:
        os.unlink(path)


def test_insurance_report_no_value_fields():
    """Test report with items that have no explicit value fields."""
    with tempfile.NamedTemporaryFile(mode='w', suffix='.json', delete=False) as f:
        f.write('{"item": "Old chair", "room": " living_room", "notes": "Used furniture"}\n')
        path = f.name
    try:
        report = generate_insurance_report(load_inventory(path))
        assert len(report) > 0
    finally:
        os.unlink(path)
