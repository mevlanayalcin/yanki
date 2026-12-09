"""The edge worker must advertise the same version as pyproject.toml."""

from __future__ import annotations

import re
import sys
from pathlib import Path

import pytest

import yanki

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / 'scripts'))

from _version import read_version, render_worker_module  # noqa: E402


def test_read_version_matches_package_version() -> None:
    assert read_version() == yanki.__version__


def test_generated_worker_module_is_current() -> None:
    uretilen = ROOT / 'cloudflare' / 'version.generated.mjs'
    assert uretilen.read_text(encoding='utf-8') == render_worker_module()


def test_worker_reports_generated_version() -> None:
    kaynak = (ROOT / 'cloudflare' / 'worker.mjs').read_text(encoding='utf-8')
    assert 'from "./version.generated.mjs"' in kaynak
    assert re.search(r'engineVersion:\s*ENGINE_VERSION\b', kaynak)
    assert not re.search(r'engineVersion:\s*["\']', kaynak)


def test_read_version_fails_without_project_table(tmp_path: Path) -> None:
    bozuk = tmp_path / 'pyproject.toml'
    bozuk.write_text('[build-system]\nrequires = []\n', encoding='utf-8')
    with pytest.raises(ValueError):
        read_version(bozuk)
