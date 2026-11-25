import re

from django import template
from django.utils.html import conditional_escape
from django.utils.safestring import mark_safe
from django.utils.text import Truncator

register = template.Library()


@register.filter
def about_text(value):
    """Render the small, safe formatting vocabulary used by About sections."""
    lines = str(value or "").splitlines()
    blocks = []
    paragraph = []

    def inline(text):
        safe = conditional_escape(text)
        safe = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", safe)
        safe = re.sub(r"==(.+?)==", r'<mark class="text-highlight">\1</mark>', safe)
        return safe

    def flush_paragraph():
        if paragraph:
            blocks.append("<p>" + "<br>".join(inline(line) for line in paragraph) + "</p>")
            paragraph.clear()

    for line in lines:
        heading = re.match(r"^(#{1,3})\s+(.+)$", line)
        if heading:
            flush_paragraph()
            level = len(heading.group(1)) + 1
            blocks.append(f"<h{level}>{inline(heading.group(2))}</h{level}>")
        elif line.strip():
            paragraph.append(line)
        else:
            flush_paragraph()
    flush_paragraph()
    return mark_safe("\n".join(blocks))


@register.filter
def about_preview(value, length=220):
    """Return a readable, plain-text excerpt from About-section Markdown."""
    text = str(value or "")
    text = re.sub(r"(?m)^\s*#{1,6}\s+", "", text)
    text = re.sub(r"\*\*(.+?)\*\*", r"\1", text)
    text = re.sub(r"==(.+?)==", r"\1", text)
    text = re.sub(r"(?m)^\s*[-*+]\s+", "", text)
    text = re.sub(r"(?m)^\s*\d+[.)]\s+", "", text)
    text = re.sub(r"\s+", " ", text).strip()
    return Truncator(text).chars(int(length))
