"""The generator reads the spec as YAML 1.2. No server needed."""

from __future__ import annotations

import importlib.util
from pathlib import Path

import yaml

SCRIPT = Path(__file__).parent.parent / "scripts" / "generate.py"

SPEC = """
components:
  schemas:
    Trigger:
      type: object
      properties:
        on: {type: string, enum: [on, off, yes, no]}
        enabled: {type: boolean, nullable: true}
paths: {}
"""


def _generate():
    spec = importlib.util.spec_from_file_location("generate", SCRIPT)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def test_yaml_1_1_booleans_stay_strings():
    generate = _generate()
    spec = yaml.load(SPEC, Loader=generate.SpecLoader)
    props = spec["components"]["schemas"]["Trigger"]["properties"]
    assert props["on"]["enum"] == ["on", "off", "yes", "no"]
    assert props["enabled"]["nullable"] is True

    gen = generate.Generator(spec)
    gen.build()
    assert "    on: str | None = None\n" in gen.emit_models()
