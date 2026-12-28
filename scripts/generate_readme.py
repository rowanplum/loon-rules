#!/usr/bin/env python3
"""扫描仓库根目录的 .lsr 文件，自动生成 README 里的规则文件表格。

每个 .lsr 文件头部用注释写元信息：
    # 名称: X / Twitter
    # 说明: 一句话说明
    # 策略: 全球手动策略（代理）

改规则时只改 .lsr 文件，README 表格由本脚本（或 GitHub Actions）自动更新。
"""
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
BEGIN = "<!-- BEGIN GENERATED: 规则文件表（勿手动编辑） -->"
END = "<!-- END GENERATED -->"
RAW_BASE = "https://raw.githubusercontent.com/rowanplum/loon-rules/main"

def parse(path: Path):
    meta = {"名称": path.stem, "说明": "", "策略": ""}
    count = 0
    for line in path.read_text(encoding="utf-8").splitlines():
        line = line.strip()
        if not line:
            continue
        if line.startswith("#"):
            m = re.match(r"#\s*(名称|说明|策略)\s*[:：]\s*(.+)", line)
            if m:
                meta[m.group(1)] = m.group(2).strip()
        else:
            count += 1
    return meta, count

def build_table() -> str:
    rows = ["| 文件 | 名称 | 说明 | 订阅策略 | 规则数 | 订阅链接 |",
            "|---|---|---|---|---|---|"]
    for path in sorted(ROOT.glob("*.lsr")):
        meta, count = parse(path)
        rows.append(
            f"| `{path.name}` | {meta['名称']} | {meta['说明']} | {meta['策略']} "
            f"| {count} | [raw]({RAW_BASE}/{path.name}) |"
        )
    return "\n".join(rows)

def main():
    readme = ROOT / "README.md"
    text = readme.read_text(encoding="utf-8")
    table = build_table()
    block = f"{BEGIN}\n\n{table}\n\n{END}"
    if BEGIN in text and END in text:
        text = re.sub(re.escape(BEGIN) + r".*?" + re.escape(END), block, text, flags=re.S)
    else:
        text = text.rstrip() + "\n\n## 规则文件\n\n" + block + "\n"
    readme.write_text(text, encoding="utf-8")
    print("README 已更新")

if __name__ == "__main__":
    main()
