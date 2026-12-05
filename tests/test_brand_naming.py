"""Brand naming regression tests (Accessories, Qt app).

Static string checks - no display needed, CI-safe.

* ThemeManagerQt app_name is VidaPay-GFH (no lowercase vidapay-gfh)
* the Verge-style band texture stays out of the GFH app (Verge apps only)
"""
import pathlib

ROOT = pathlib.Path(__file__).resolve().parents[1]

APP_FILE = ROOT / "GFH_Accessories_Ordering_Qt.py"
HEADER_MANAGER = ROOT / "header_manager_qt.py"


def _source(path):
    assert path.exists(), f"missing expected source file: {path}"
    return path.read_text(encoding="utf-8")


def test_theme_app_name_uses_caps():
    src = _source(APP_FILE)
    assert 'app_name="VidaPay-GFH"' in src
    assert "vidapay-gfh" not in src


def test_band_texture_not_used():
    for path in (APP_FILE, HEADER_MANAGER):
        assert "draw_band_texture" not in _source(path), f"{path.name} references the band texture"
