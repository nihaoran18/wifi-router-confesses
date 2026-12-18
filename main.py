from pathlib import Path
Path("/output").mkdir(parents=True, exist_ok=True)
Path("/output/entry.txt").write_text("I disconnect at 11:58 p.m. because your neighbor's microwave pays me in popcorn to ruin your ranked match.", encoding="utf-8")
