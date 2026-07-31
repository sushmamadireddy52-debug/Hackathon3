from django import template
from django.utils.safestring import mark_safe

register = template.Library()

try:
    import markdown as _md
except Exception:
    _md = None


@register.filter(name='markdownify')
def markdownify(text):
    """Render Markdown to HTML. Requires the `markdown` package.

    Falls back to simple escaping with line breaks if `markdown` isn't installed.
    """
    if not text:
        return ''
    if _md:
        # enable fenced code blocks and codehilite if available
        extensions = ['fenced_code', 'codehilite']
        html = _md.markdown(text, extensions=extensions)
        return mark_safe(html)
    # fallback: basic replacement
    escaped = (text.replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;'))
    return mark_safe(escaped.replace('\n', '<br/>'))
