"""Render both directory tables and check the catalog without network access."""
import argparse
from datetime import date
import json
from pathlib import Path
import re
from urllib.parse import urlsplit, unquote

ROOT = Path(__file__).resolve().parents[1]
LANGS = {"en": "README.md", "zh": "README.zh-CN.md"}
TITLES = {
    "chat": ("Chat", "对话与文档"),
    "code": ("Coding agents", "编程助手"),
    "api": ("Model APIs", "模型接口"),
    "agents": ("Agent frameworks", "智能体框架"),
    "local": ("Local inference", "本地推理"),
    "eval": ("Evaluation", "评测工具"),
}
START, END = "<!-- catalog:start -->", "<!-- catalog:end -->"


def require(condition, message):
    if not condition:
        raise ValueError(message)


def unique_keys(pairs):
    obj = {}
    for k, v in pairs:
        require(k not in obj, f"Duplicate JSON key {k}")
        obj[k] = v
    return obj


def valid_cell(value):
    return (isinstance(value, str) and value.strip() == value and bool(value)
            and not re.search(r"[\r\n|<>\[\]]", value))


def load_catalog(path):
    data = json.loads(path.read_text(encoding="utf-8"), object_pairs_hook=unique_keys)
    require(isinstance(data, dict) and data.keys() == TITLES.keys(), "Unexpected or missing categories")
    names, urls = set(), set()
    for key, entries in data.items():
        require(isinstance(entries, list) and entries, f"Empty category {key}")
        for index, row in enumerate(entries):
            loc = f"{key}[{index}]"
            require(isinstance(row, dict) and set(row) == {"name", "url", "source", "en", "zh", "checked"},
                    f"{loc} requires name, url, source, en, zh and checked")
            require(valid_cell(row["name"]), f"{loc} invalid name")
            for field in ["url", "source"]:
                value = row[field]
                require(isinstance(value, str) and re.fullmatch(r"https://[^\s()<>|\\]+", value),
                        f"{loc} invalid HTTPS link")
                parsed = urlsplit(value)
                require(parsed.hostname and not parsed.username and not parsed.password, f"{loc} invalid host")
            name = row["name"].casefold()
            url = row["url"].rstrip("/").casefold()
            require(name not in names and url not in urls, f"{loc} duplicate project {name}")
            names.add(name)
            urls.add(url)
            for lang in LANGS:
                cells = row[lang]
                require(isinstance(cells, list) and len(cells) == 2 and all(map(valid_cell, cells)),
                        f"{loc} {lang} needs two single-line cells")
            require(isinstance(row["checked"], str) and
                    date.fromisoformat(row["checked"]).isoformat() == row["checked"], f"{loc} invalid date")
    return data


def render(data, lang):
    en = lang == "en"
    total = sum(map(len, data.values()))
    count = f"**{total} projects** across {len(data)} categories" if en else f"**{total} 个项目**，共 {len(data)} 类"
    lines = [START, "", count, ""]
    for key, titles in TITLES.items():
        lines += ["## " + titles[0 if en else 1], "",
                  "| Project | Use it for | Check before switching | Source |" if en else
                  "| 项目 | 适用场景 | 切换前检查 | 来源 |",
                  "| --- | --- | --- | --- |"]
        for item in sorted(data[key], key=lambda row: row["name"].casefold()):
            task, check = item[lang]
            source = "Ref" if en else "资料"
            lines.append(f"| [{item['name']}]({item['url']}) | {task} | {check} | [{source}]({item['source']}) |")
        lines.append("")
    return "\n".join(lines + [END])


def validate_docs():
    pages = [*ROOT.glob("*.md"), *ROOT.glob("guides/*.md"), *ROOT.glob("docs/*.md")]
    for page in pages:
        content = page.read_text(encoding="utf-8")
        for snippet in re.findall(r"```json\n(.*?)\n```", content, re.S):
            json.loads(snippet, object_pairs_hook=unique_keys)
        for url in re.findall(r"\]\(([^)]+)\)", content):
            if url.startswith("https://"):
                continue
            relative, _, anchor = unquote(url).partition("#")
            target = (page.parent / relative).resolve() if relative else page
            require(target.is_relative_to(ROOT) and target.is_file(), f"{page.name} broken link {url}")
            if anchor:
                headings = re.findall(r"^#+ (.+)$", target.read_text(encoding="utf-8"), re.M)
                ids = {re.sub(r"[^\w -]", "", h.lower()).replace(" ", "-") for h in headings}
                require(anchor in ids, f"{page.name} missing heading {url}")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="Fail if a table is stale, without editing")
    parser.add_argument("--oldest", type=int, default=0, help="List N entries due for review first")
    args = parser.parse_args()
    data = load_catalog(ROOT / "catalog.json")
    for lang, filename in LANGS.items():
        path = ROOT / filename
        current = path.read_text(encoding="utf-8")
        require(current.count(START) == current.count(END) == 1 and current.index(START) < current.index(END),
                f"{filename} needs one pair of catalog markers")
        new = current.partition(START)[0] + render(data, lang) + current.partition(END)[2]
        if current != new:
            require(not args.check, f"{filename} out of date. Run python scripts/catalog.py")
            path.write_text(new, encoding="utf-8", newline="\n")
    validate_docs()
    entries = [item for group in data.values() for item in group]
    print(f"OK - {len(entries)} projects, {len(data)} categories, two READMEs, local links and JSON examples")
    for row in sorted(entries, key=lambda r: (r["checked"], r["name"]))[:max(0, args.oldest)]:
        print(row["checked"], row["name"], row["source"])


if __name__ == "__main__":
    try:
        main()
    except (ValueError, OSError) as error:
        raise SystemExit(str(error))
