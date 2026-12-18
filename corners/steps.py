"""Load a numbered step (01_corners.py, 02_figures.py, ...) as a module.

The step files start with a digit so they sort in running order, which means a plain import cannot reach them.
"""

from __future__ import annotations

import importlib.util
from pathlib import Path
from types import ModuleType

HERE = Path(__file__).resolve().parent


def load_step(filename: str) -> ModuleType:
    path = HERE / filename
    spec = importlib.util.spec_from_file_location(f"step_{path.stem}", path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module
