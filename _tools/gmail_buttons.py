"""Computers often can't open mailto: links, so each email button gets a twin that opens Gmail.
Phones keep the mailto: button (class touch-only); computers get the twin (class desk-btn)."""
import re

BUTTON = re.compile(r'<a [^>]*?class="[^"]*\btouch-only\b[^"]*" href="mailto:[^"]*"[^>]*>.*?</a>', re.S)


def twin(m):
    a = m.group(0)

    def gmail(h):
        to, _, query = h.group(1).partition("?")
        query = query.replace("subject=", "su=")
        return ('href="https://mail.google.com/mail/?view=cm&amp;fs=1&amp;to=' + to
                + ("&amp;" + query if query else "") + '" target="_blank" rel="noopener"')

    copy = re.sub(r'href="mailto:([^"]*)"', gmail, a, count=1).replace("touch-only", "desk-btn", 1)
    return a + copy


def add(html):
    return BUTTON.sub(twin, html)
