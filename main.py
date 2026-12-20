"""Entry: one comedy line, make.fun competition entry."""
import os
from pathlib import Path
LINE = """Hi honey it is mom. The computer man said I won a cruise but first I need to buy gift cards is that normal love mom"""
out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
out.mkdir(parents=True, exist_ok=True)
(out / "entry.txt").write_text(LINE, encoding="utf-8")
