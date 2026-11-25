from django import template


register = template.Library()


@register.filter
def get_attr(obj, attr_name):
    display_method = getattr(obj, f"get_{attr_name}_display", None)
    if callable(display_method):
        return display_method()
    value = getattr(obj, attr_name, "")
    if callable(value):
        return value()
    return value


@register.filter
def split_lines(value):
    if not value:
        return []
    return [line.strip() for line in value.splitlines() if line.strip()]


@register.filter
def get_item(mapping, key):
    return mapping.get(key, 0)
