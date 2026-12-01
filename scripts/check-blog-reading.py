#!/usr/bin/env python3
"""Compare published blog recommendations with the per-language editorial CSVs."""

import argparse
import csv
import re
from collections import Counter
from pathlib import Path
from urllib.parse import urljoin, urlsplit

from bs4 import BeautifulSoup, Tag
import yaml


SECTIONS = ("ai", "cloud", "db", "misc", "pg", "pigsty", "trip")
OWN_HOSTS = {"vonng.com", "www.vonng.com", "blog.vonng.com"}
HAND_HEADING = re.compile(
    r"^[\d一二三四五六七八九十、.\s]*(?:推荐阅读|相关阅读|参考阅读|延伸阅读|更多游记|"
    r"阅读更多|延展阅读|推荐文章|相关文章|拓展阅读|扩展阅读|往期文章|进一步阅读|"
    r"further reading|related (?:reading|posts|articles|links)|read more|see also|"
    r"more travelogues|recommended reading)$", re.I,
)
SHELL_CLASSES = {
    "td-article-info", "td-article-meta", "td-page-heading", "td-byline",
    "td-page-end", "related-reading", "td-article-header", "td-featured-banner",
    "td-series-strip",
}
INLINE = re.compile(r"(?:延伸阅读|推荐阅读|相关阅读|further reading|read (?:also|more))\s*[:：]", re.I)


def bundle(link, route, bundles):
    url = urlsplit(urljoin("https://vonng.com" + route, link["href"]))
    key = url.path.strip("/").removeprefix("en/")
    if url.fragment and url.path == route:
        return None
    if url.hostname in OWN_HOSTS and key in bundles:
        return key, url.path
    return None


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--audit-dir", type=Path, required=True)
    parser.add_argument("--public-dir", type=Path, default=Path("public"))
    parser.add_argument("--report", type=Path)
    args = parser.parse_args()
    sources = sorted(p for sec in SECTIONS for p in (Path("content") / sec).rglob("index.md"))
    bundles = {p.parent.relative_to("content").as_posix() for p in sources}
    manifest = {}
    for section in SECTIONS:
        with (args.audit_dir / f"{section}-reading.csv").open(encoding="utf-8", newline="") as stream:
            for item in csv.DictReader(stream):
                rows = manifest.setdefault(item["文章相对路径"], {})
                key = item["目标文章包"]
                if key in rows:
                    raise ValueError(f"Duplicate target in reading CSV: {item['文章相对路径']} {key}")
                rows[key] = item

    results = []
    for src in sources:
        key = src.parent.relative_to("content").as_posix()
        for en, version in ((False, src), (True, src.with_name("index.en.md"))):
            if not version.is_file():
                continue
            route = ("/en/" if en else "/") + key + "/"
            path = args.public_dir / route.strip("/") / "index.html"
            draft = yaml.safe_load(version.read_text().split("\n---\n", 1)[0][4:]).get("draft", False)
            if draft and not path.exists():
                continue
            issues = []
            if not path.is_file():
                results.append([str(version), route, 0, 0, 0, "缺少构建页面"])
                continue
            if draft:
                issues.append("草稿混入生产目录")
            expected = manifest.get(str(version), {})
            tree = BeautifulSoup(path.read_bytes(), "html.parser", from_encoding="utf-8")
            article = tree.select_one(".td-content")
            if article is None:
                results.append([str(version), route, 0, 0, 0, "缺少正文"])
                continue
            widgets = article.select("section.related-reading")
            if len(widgets) > 1:
                issues.append("重复的推荐模块")
            hand = {k for k, row in expected.items() if row["位置"] == "作者手写"}
            counted = Counter()
            reading = []
            deferred = {}
            heading = 0
            for block in article.children:
                if not isinstance(block, Tag) or block.name in {"nav", "header"} or SHELL_CLASSES.intersection(block.get("class", [])):
                    continue
                if re.fullmatch(r"h[1-6]", block.name):
                    level = int(block.name[-1])
                    if heading and level <= heading:
                        heading = 0
                    if HAND_HEADING.match(block.get_text(" ", strip=True).strip(" #：:")):
                        heading = level
                explicit = heading or INLINE.search(block.get_text(" ", strip=True)[:65])
                for link in block.select("a[href]"):
                    target = bundle(link, route, bundles)
                    if not target:
                        continue
                    if explicit:
                        reading.append((link, *target))
                        counted[target[0]] += 1
                    elif target[0] in hand:
                        deferred[target[0]] = (link, *target)
            for k, entry in deferred.items():
                if not counted[k]:
                    reading.append(entry)
                    counted[k] += 1
            source_order = {id(link): pos for pos, link in enumerate(article.select("a[href]"))}
            reading.sort(key=lambda entry: source_order[id(entry[0])])
            manual_count = len(reading)
            for widget in widgets:
                for link in widget.select("li a[href]"):
                    target = bundle(link, route, bundles)
                    if not target:
                        issues.append("精选项非站内博客 " + link["href"])
                        continue
                    reading.append((link, *target))
                    counted[target[0]] += 1
            for link, target, url in reading:
                target_en = args.public_dir / "en" / target / "index.html"
                preferred = ("/en/" if en and target_en.is_file() else "/") + target + "/"
                if url != preferred or not (args.public_dir / url.strip("/") / "index.html").is_file():
                    issues.append("目标语言、路径或构建结果不符 " + url)
                if en and not url.startswith("/en/") and not re.search(
                    r"in Chinese|Chinese only|中文", link.parent.get_text(" ", strip=True), re.I
                ):
                    issues.append("缺少中文语言标记 " + url)
            if key in counted:
                issues.append("自引用")
            if any(n > 1 for n in counted.values()):
                issues.append("重复目标 " + ", ".join(k for k, n in counted.items() if n > 1))
            if set(counted) != set(expected):
                issues.append("与清单差异 " + ", ".join(sorted(set(counted) ^ set(expected))))
            elif [key for _, key, _ in reading] != list(expected):
                issues.append("推荐顺序与清单不同")
            if not 5 <= len(counted) <= 15:
                issues.append("推荐数量超出 5–15")
            results.append([str(version), route, len(counted), manual_count, len(reading) - manual_count, " | ".join(issues)])
    if args.report:
        with args.report.open("w", encoding="utf-8", newline="") as stream:
            writer = csv.writer(stream, lineterminator="\n")
            writer.writerow(["语言版本", "页面", "唯一站内目标", "作者手写", "模板精选", "异常"])
            writer.writerows(results)
    failures = [row for row in results if row[-1]]
    for row in failures[:30]:
        print(row[0], row[-1])
    print(f"Checked {len(results)} published blog pages; {len(failures)} pages with findings")
    return bool(failures)


if __name__ == "__main__":
    raise SystemExit(main())
