"""Shared pytest configuration for the project test suite."""

from __future__ import annotations

import sys
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[1]
API_DIR = PROJECT_ROOT / "2. API"

sys.path.insert(0, str(API_DIR))
