"""Data model package for oncology-brca-linkml."""

from pathlib import Path
from .oncology_brca_linkml import *  # noqa: F403

THIS_PATH = Path(__file__).parent

SCHEMA_DIRECTORY = THIS_PATH.parent / "schema"
MAIN_SCHEMA_PATH = SCHEMA_DIRECTORY / "oncology_brca_linkml.yaml"
