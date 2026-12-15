import json
import sys
import urllib.request
from pathlib import Path
from urllib.parse import urljoin


def main() -> None:
    url, out = sys.argv[1], Path(sys.argv[2])
    with urllib.request.urlopen(url, timeout=60) as response:
        schema = json.load(response)
    for server in schema.get("servers", []):
        server["url"] = urljoin(url, server["url"])
    out.write_text(json.dumps(schema, indent=2) + "\n")


if __name__ == "__main__":
    main()
