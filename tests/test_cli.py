"""tamga komut satırı: --version (KiCad'siz)."""
from importlib.metadata import version

import pytest

from tamga_pcb import server


@pytest.mark.parametrize("flag", ["--version", "-V"])
def test_version_prints_and_exits(monkeypatch, capsys, flag):
    monkeypatch.setattr("sys.argv", ["tamga", flag])
    # --version sunucuyu başlatmamalı
    monkeypatch.setattr(server.mcp, "run", lambda *a, **k: pytest.fail("mcp.run() called"))
    with pytest.raises(SystemExit) as exc:
        server.main()
    assert exc.value.code == 0
    assert capsys.readouterr().out == f"tamga-pcb {version('tamga-pcb')}\n"
