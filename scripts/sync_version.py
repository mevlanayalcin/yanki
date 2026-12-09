#!/usr/bin/env python3
"""Regenerate cloudflare/version.generated.mjs from pyproject.toml."""
from __future__ import annotations

from _version import write_worker_version


if __name__ == '__main__':
    print(f'Wrote cloudflare/version.generated.mjs for yanki {write_worker_version()}.')
