from pathlib import Path
from addressablestools import parse_binary

catalog = parse_binary(Path("catalog.bin").read_bytes())
with Path("paths.txt").open("a", encoding="utf-8") as export_path:
    for item in catalog.resources.values():
        for resource in item:
            export_path.write(resource.internal_id + "\n")