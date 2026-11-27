"""Adds FAQPage structured data to a built home page, taken from its visible FAQ (any language)."""
import html, json, re

ITEM = re.compile(r'<details><summary>(.*?)</summary><div class="faq-answer">(.*?)</div></details>', re.S)


def _text(x):
    return html.unescape(re.sub(r"<[^>]+>", "", x)).strip()


def add(page):
    items = ITEM.findall(page)
    assert items, "no FAQ found"
    data = json.dumps({"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": _text(q), "acceptedAnswer": {"@type": "Answer", "text": _text(a)}}
        for q, a in items]}, ensure_ascii=False).replace("</", "<\\/")
    return page.replace("</head>", '<script type="application/ld+json">%s</script>\n</head>' % data, 1)
