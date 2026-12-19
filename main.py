"""JSON Cleanup Sprint entry (standard library only).

The judged text is a Node.js 22 program (stdlib only): it reads a JSON
array from stdin, keeps the first record per id in one Map pass, sorts
survivors by ascending numeric id, and writes the JSON array to stdout
with every field preserved. Written to /output/entry.txt.
"""
import os
from pathlib import Path

PROGRAM = """// JSON cleanup: first record per id wins, sorted by numeric id.
const chunks = [];
process.stdin.setEncoding("utf8");
process.stdin.on("data", (chunk) => chunks.push(chunk));
process.stdin.on("end", () => {
  const records = JSON.parse(chunks.join("") || "[]");
  const firstById = new Map();
  for (const record of records) {
    if (!firstById.has(record.id)) firstById.set(record.id, record);
  }
  const cleaned = [...firstById.values()].sort((a, b) => (a.id < b.id ? -1 : a.id > b.id ? 1 : 0));
  process.stdout.write(JSON.stringify(cleaned));
});
"""


def main():
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(PROGRAM, encoding="utf-8")


if __name__ == "__main__":
    main()
