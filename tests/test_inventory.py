"""Offline pytest tests for generate_inventory.py (no Ollama dependency)."""

import json
import os
import sys
import tempfile

sys.path.insert(0, os.path.dirname(__file__) or ".")

from generate_inventory_report import load_inventory, generate_report


def test_load_inventory_empty():
    """Test loading inventory from a file with no items."""
    with tempfile.NamedTemporaryFile(mode='w', suffix='.json', delete=False) as f:
        f.write("")
        path = f.name
    try:
        items = load_inventory(path)
        assert items == []
    finally:
        os.unlink(path)


def test_load_inventory_with_items():
    """Test loading inventory with multiple items."""
    with tempfile.NamedTemporaryFile(mode='w', suffix='.json', delete=False) as f:
        f.write('{"item": "Test Item", "room": "test", "notes": "a test"}\n')
        path = f.name
    try:
        items = load_inventory(path)
        assert len(items) == 1
        assert items[0]["item"] == "Test Item"
    finally:
        os.unlink(path)


def test_load_inventory_multiple_items():
    """Test loading multiple JSON lines."""
    with tempfile.NamedTemporaryFile(mode='w', suffix='.json', delete=False) as f:
        f.write('{"item": "Item 1", "room": "kitchen", "notes": "first"}\n')
        f.write('{"item": "Item 2", "room": "bedroom", "notes": "second"}\n')
        f.write('{"item": "Item 3", "room": "kitchen"}\n')
        path = f.name
    try:
        items = load_inventory(path)
        assert len(items) == 3
    finally:
        os.unlink(path)


def test_generate_report_basic():
    """Test that generate_report produces text output."""
    with tempfile.NamedTemporaryFile(mode='w', suffix='.json', delete=False) as f:
        f.write('{"item": "Dyson V15", "room": "hallway", "date_acquired": "2023-11-01", "notes": "vacuum cleaner"}\n')
        path = f.name
    try:
        report = generate_report(items := load_inventory(path))
        assert "Dyson V15" in report
        assert "hallway" in report
    finally:
        os.unlink(path)


def test_generate_report_empty():
    """Test report generation with no items."""
    with tempfile.NamedTemporaryFile(mode='w', suffix='.json', delete=False) as f:
        path = f.name
    try:
        report = generate_report(items := load_inventory(path))
        assert "No items" in report or len(report) > 0
    finally:
        os.unlink(path)
