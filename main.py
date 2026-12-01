import os
from pathlib import Path


LINE = 'I’m a dog, and my human says I’m food-motivated like he didn’t name the kitchen “the place where hope lives.”'
output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
output_dir.mkdir(parents=True, exist_ok=True)
(output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
print(LINE)
