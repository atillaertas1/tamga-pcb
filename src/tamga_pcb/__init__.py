"""tamga-pcb: AI destekli KiCad PCB tasarımı için MCP sunucusu."""
from importlib.metadata import PackageNotFoundError, version

try:
    # pyproject.toml'daki sürüm; elle yazılmaz ki sürüm çıkarırken tek yer değişsin
    __version__ = version("tamga-pcb")
except PackageNotFoundError:  # paket kurulmadan kaynak dizinden çalıştırılırsa
    __version__ = "unknown"
