from pathlib import Path

import pytest


def pytest_generate_tests(metafunc: pytest.Metafunc) -> None:
    if "detection_dir" in metafunc.fixturenames:
        root = Path(__file__).resolve().parents[1] / "detections"
        folders = sorted(path for path in root.iterdir() if path.is_dir())
        assert folders, "No detection folders found"
        metafunc.parametrize("detection_dir", folders, ids=[path.name for path in folders])
