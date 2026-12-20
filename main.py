"""Mom just learned to text: one message, the whole adventure. make.fun entry."""
import os
from pathlib import Path

# One comedy line: Mom's first text is already a phishing masterpiece.
LINE = (
    "Hi sweetie it is Mom typing very slowly. A nice computer man says I won"
    " a cruise and only need to mail him gift cards first, is that how"
    " cruises work? Also I love you. Love, Mom"
)

out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
out_dir.mkdir(parents=True, exist_ok=True)
(out_dir / "entry.txt").write_text(LINE, encoding="utf-8")
