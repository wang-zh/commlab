from __future__ import annotations

import commlab


def test_package_exposes_version() -> None:
    assert commlab.__version__ == "0.1.0"
