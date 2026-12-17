from pathlib import Path

ENTRY = r'''// main.mjs: one read, one scan, one Set, one write.
import { readFileSync as read, writeFileSync as write,
         readdirSync, mkdirSync } from "node:fs";
mkdirSync("/output", { recursive: true });
for (const file of readdirSync("/input")) {
  if (!file.endsWith(".in")) continue;
  const text = read("/input/" + file, "utf8");
  const seen = new Set(), kept = [];
  let pos = 0, header = true;
  // Whole-line rows; no split array, no field parsing. A final
  // newline ends the scan (trailing empty line ignored).
  while (pos < text.length) {
    let end = text.indexOf("\n", pos);
    if (end < 0) end = text.length;
    const row = text.slice(pos, end);
    pos = end + 1;
    if (header) { kept.push(row); header = false; continue; }
    const n = seen.size;
    seen.add(row); // one hash lookup decides keep or drop
    if (seen.size > n) kept.push(row);
  }
  write("/output/" + file.slice(0, -3) + ".out",
        kept.length ? kept.join("\n") + "\n" : ""); // "\n" endings
}
'''


def main() -> None:
    out = Path("/output")
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
