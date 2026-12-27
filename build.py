"""Build the English notebook from curated public records. Works offline."""
from datetime import date
from html import escape
from pathlib import Path
from string import Template
from xml.etree import ElementTree as ET
import argparse
import hashlib
import json
import re
import figures

SITE = "https://iameztoy.github.io/erdos-notebook/"
REPO = "https://github.com/iameztoy/erdos-notebook"
PROFILE = "https://mathmining.xyz/m/iban-ameztoy/"
ARROW = '<svg aria-hidden="true" width="16" height="16" viewBox="0 0 16 16" fill="none" stroke="currentColor" stroke-width="1.5"><path d="M3 13 13 3M4 3h9v9"/></svg>'
BADGE = '<span class="badge"><svg aria-hidden="true" width="15" height="15" viewBox="0 0 16 16" fill="none" stroke="currentColor" stroke-width="1.6"><circle cx="8" cy="8" r="6.8"/><path d="m4.5 8 2.4 2.5 4.7-5"/></svg> Verified partial</span>'
FIELDS = set("problem published review title category summary statement formula math scope method reading verification lean theorem later references journal".split())


def template(name, **values):
    return Template((Path("templates") / name).read_text(encoding="utf-8")).substitute(
        site=SITE, repo=REPO, profile=PROFILE, external=ARROW, **values)


def validate(rows):
    if not rows:
        raise ValueError("Missing records.")
    seen = set()
    if len({r["review"] for r in rows}) != len(rows):
        raise ValueError("Duplicate review.")
    for row in rows:
        number = row["problem"]
        if set(row) - {"points", "anchor"} != FIELDS or type(number) is not int or number < 1:
            raise ValueError(f"Check record fields for {number}")
        anchor = row.get("anchor", "")
        if number == 1086:
            if (row.get("points"), anchor) not in {(11, ""), (12, "twelve")}:
                raise ValueError("Check geometry example and anchor.")
        elif number == 1192:
            sections = {"m2c06h": "", "osb8xi": "ratios"}
            if "points" in row or sections.get(row["review"].rsplit("/", 1)[-1]) != anchor:
                raise ValueError("Check energy review and anchor.")
        elif {"anchor", "points"} & row.keys():
            raise ValueError("Unexpected geometry fields.")
        if (number, anchor) in seen or not re.fullmatch(r"4[.]\d+[.]\d+", row["lean"]):
            raise ValueError("Duplicate note or invalid Lean version.")
        seen.add((number, anchor))
        date.fromisoformat(row["published"])
        declarations = row["theorem"].split(" and ")
        if any(not re.fullmatch(r"[A-Za-z_]\w*(?:[.][A-Za-z_]\w*)+", name) for name in declarations):
            raise ValueError(f"Check the public Lean declaration for #{number}.")
        if not re.fullmatch(r"https://erdosproblemaday[.]com/submission/[a-z0-9]{6}", row["review"]):
            raise ValueError("Expected an individual EPAD review.")
        for label, url in row["references"]:
            if not label or not url.startswith("https://"):
                raise ValueError("Invalid reference")
        for el in ET.fromstring("<math>" + row["math"] + "</math>").iter():
            tags = {"math", "mo", "mi", "mn", "mfrac", "mrow", "munder", "msup", "msub"}
            if el.tag not in tags or el.attrib not in ({}, {"mathvariant": "normal"}):
                raise ValueError("Unexpected MathML element.")


def page(path, title, description, body):
    return template("layout.html", home="index.html" if path else "", canonical=SITE+path,
                    pending_current=' aria-current="page"' if path == "submissions.html" else "",
                    title=escape(title), description=escape(description), body=body)


def display_date(iso_date):
    return date.fromisoformat(iso_date).strftime("%d %b %Y").lstrip("0")


def submission_index():
    """Keep the dated submission list separate from the verified records and feed."""
    pending = json.loads(Path("pending.json").read_text(encoding="utf-8"))
    seen = set()
    for item in pending:
        if set(item) != {"problem", "submitted", "topic"}:
            raise ValueError("Only a problem number, submission date and public topic are allowed.")
        number, topic = item["problem"], item["topic"]
        if type(number) is not int or number < 1 or number in seen:
            raise ValueError("Expected distinct problem numbers in this submission list.")
        seen.add(number)
        if not isinstance(topic, str) or not re.fullmatch(r"[\w ’?,\[\]()-]{3,88}", topic):
            raise ValueError(f"Check the public topic for #{number}.")
        if date.fromisoformat(item["submitted"]).isoformat() != item["submitted"]:
            raise ValueError("Expected an ISO calendar date.")

    links, table, filters = [], [], []
    for item in sorted(pending, key=lambda x: x["problem"]):
        number, iso = item["problem"], item["submitted"]
        day = display_date(iso)
        topic = escape(item["topic"])
        url = f"https://erdosproblemaday.com/problem/{number}"
        links.append(f"""    <li id="problem-{number}" data-day="{iso}">
      <a href="{url}"><span class="number">#{number}</span>
        <span class="submission-topic">{topic}</span>
        <time datetime="{iso}">{day}</time>{ARROW}</a>
    </li>""")
        table.append(f"| [#{number}]({url}) | {topic} | {day} |")
    days = sorted({p["submitted"] for p in pending})
    period = "Submission dates"
    if days:
        period = display_date(days[-1])
        if len(days) > 1:
            start = str(date.fromisoformat(days[0]).day) if days[0][:7] == days[-1][:7] else display_date(days[0])
            period = f"{start}–{period}"
    for day in days:
        total = sum(p["submitted"] == day for p in pending)
        filters.append(f'<button type="button" data-date="{day}" aria-pressed="false">'
                       f'{display_date(day)[:-5]} <span>{total}</span></button>')
    note = "This list reflects the public submission index on 27 December 2026."
    body = template("submissions.html", total=len(pending), period=period, items="\n".join(links),
                    dates="\n".join(filters), followup=note)
    return page("submissions.html", "Pending submissions · The Erdős Notebook",
                "Iban Ameztoy’s submissions to Erdős Problem a Day awaiting final verification.", body), {
        "pending": len(pending), "pending_rows": "\n".join(table), "followup": note}


def generate():
    rows = sorted(json.loads(Path("records.json").read_text(encoding="utf-8")),
                  key=lambda r: r["published"], reverse=True)
    validate(rows)
    files = figures.generate()
    cards, journal, table, entries = [], [], [], []
    geometry = {}
    energy = {}
    for row in rows:
        r = {k: escape(str(v)) for k, v in row.items()}
        # On narrow screens, wrap long integers only between groups of digits.
        for field in ("statement", "reading"):
            r[field] = re.sub(r"\b\d{1,3}(?:,\d{3}){6,}\b",
                              lambda m: m[0].replace(",", ",<wbr>"), r[field])
        n, published, review, title = (r[k] for k in ("problem", "published", "review", "title"))
        day = display_date(published)
        path = f"{n}.html"
        r["theorem"] = "</code> and <code>".join(escape(t) for t in row["theorem"].split(" and "))
        diagram = figures.example1086(row["points"]) if n == "1086" else ""
        anchor = row.get("anchor", "")
        suffix = "-" + anchor if anchor else ""
        if anchor:
            path += "#" + anchor
        badge = BADGE.replace("Verified partial", "Verified value") if diagram else BADGE
        equation = f'<div class="equation">{diagram}<math display="block" aria-label="{r["formula"]}">{row["math"]}</math></div>'
        references = [("Erdős Problems · Original question", "https://www.erdosproblems.com/"+n),
                      ("EPAD · Problem and community contributions", "https://erdosproblemaday.com/problem/"+n),
                      ("EPAD · Individual review", review), *row["references"]]
        links = "".join(f'<li><a href="{escape(url)}">{escape(label)} {ARROW}</a></li>' for label, url in references)
        checker = ""
        if n == "839":
            checker = f"""<p>Run the <a href="{REPO}/blob/main/checks/certificate839.py">public certificate checker</a> to test 68,340 transitions on 18,720 states. The analytic transfer requires the written argument linked below.</p>"""
        jump = article_id = ""
        if diagram:
            current, other = ("twelve", "eleven") if anchor else ("eleven", "twelve")
            article_id = f' id="{current}"'
            jump = f'<a class="back" href="#{other}">See {other} points {"↑" if anchor else "↓"}</a>'
        elif n == "1192":
            current, other = ("ratios", "sizes") if anchor else ("sizes", "ratios")
            article_id = f' id="{current}"'
            label = "See the single-list estimate ↑" if anchor else "Compare two minima ↓"
            jump = f'<a class="back" href="#{other}">{label}</a>'
        body = template("note.html", **r, date=day, equation=equation, links=links,
                        checker=checker, badge=badge, jump=jump, article_id=article_id,
                        scope_label="exact value" if diagram else "partial result")
        if diagram:
            geometry[current] = body
        elif n == "1192":
            energy[current] = body
        else:
            files[Path("docs") / path] = page(path, f"Erdős #{n} · {title}", row["summary"], body)
        cards.append(f"""
    <article class="card" id="result-{n}{suffix}">
      <div class="meta"><span class="number">#{n}</span><span class="category">{r["category"]}</span>{badge}</div>
      <h3><a href="{path}">{title}</a></h3>
      <time datetime="{published}">{day}</time>
      <p>{r["summary"]}</p>{equation}
      <div class="cardfoot"><a class="read" href="{path}" aria-label="Read the note on problem {n} · {title}">Read note <span>→</span></a>
      <a class="review" href="{review}" aria-label="EPAD review of problem {n} · {title}">EPAD review {ARROW}</a></div>
    </article>""")
        journal.append(f"""
    <li><time datetime="{published}">{day}</time>
      <h3><a href="{path}">#{n} · {title} <span>→</span></a></h3><p>{r["journal"]}</p></li>""")
        scope = "Exact value" if diagram else "Partial result"
        table.append(f'| [#{n}](https://www.erdosproblems.com/{n}) | [{title}]({SITE}{path}) | {scope} | {day} | [VERIFIED]({review}) |')
        entries.append(f"""  <entry>
    <title>#{n} · {title}</title><id>{SITE}{path}</id><link href="{SITE}{path}"/>
    <updated>{published}T00:00:00Z</updated><summary>{r["journal"]}</summary>
  </entry>""")
    if geometry:
        files[Path("docs/1086.html")] = page(
            "1086.html", "Erdős #1086 · Equal-area triangles on eleven and twelve points",
            "The exact maxima are 60 for eleven points and 74 for twelve. The general growth question remains open.",
            geometry["eleven"] + geometry["twelve"])
    if energy:
        files[Path("docs/1192.html")] = page(
            "1192.html", "Erdős #1192 · Minimum energies in cyclic covers",
            "Estimate the minimum energy for prescribed sizes and compare two minima under matching constraints.",
            energy["sizes"] + energy["ratios"])
    overview = dict(results=len(rows), problems=len({row["problem"] for row in rows}),
                    latest=display_date(rows[0]["published"]))
    files[Path("docs/submissions.html")], submitted = submission_index()
    files[Path("README.md")] = template("README.md", rows="\n".join(table), **overview, **submitted)
    body = template("index.html", cards="".join(cards), timeline="".join(journal),
                    pending=submitted["pending"], **overview)
    files[Path("docs/index.html")] = page("", "The Erdős Notebook · Iban Ameztoy",
        "Published partial results on Erdős problems, with interactive examples, formal verification notes and public reviews.", body)
    files[Path("docs/feed.xml")] = f"""<?xml version="1.0" encoding="utf-8"?>
<feed xmlns="http://www.w3.org/2005/Atom">
  <title>The Erdős Notebook</title><link href="{SITE}"/><id>{SITE}</id>
  <link rel="self" href="{SITE}feed.xml"/><author><name>Iban Ameztoy</name></author>
  <updated>{rows[0]['published']}T00:00:00Z</updated>
{chr(10).join(entries)}
</feed>
"""
    return files


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="Verify generated files and certificate identity without writing")
    args = parser.parse_args()
    digest = hashlib.sha256(Path("checks/certificate839.py").read_bytes()).hexdigest()
    if digest != "369f7d56c0114943a0e70b9438e8133f9dc8bc257aceb68386f3236a64e3986c":
        raise SystemExit("The checker differs from the original public code.")
    files = generate()
    for path, content in files.items():
        if path.suffix in {".xml", ".svg"}:
            ET.fromstring(content)
        if args.check:
            if not path.is_file() or path.read_bytes() != content.encode("utf-8"):
                raise SystemExit(f"Missing or outdated file {path}")
        else:
            path.write_text(content, encoding="utf-8")
    stale = set(Path("docs").glob("*.html")) - set(files)
    if stale:
        raise SystemExit(f"Unexpected HTML files in docs {stale}")
    print("Checked" if args.check else "Built", len(files), "files.")


if __name__ == "__main__":
    main()
