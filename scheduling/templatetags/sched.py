from django import template

from scheduling import timegrid

register = template.Library()


@register.filter
def get_item(mapping, key):
    try:
        return mapping.get(key) if hasattr(mapping, 'get') else mapping[key]
    except (KeyError, IndexError, TypeError):
        return None


@register.filter
def hm(minutes):
    """Minutes after midnight -> 7:30 AM"""
    return timegrid.fmt(int(minutes), ampm=True)


@register.filter
def hours(minutes):
    """Duration in minutes -> '1.5', '3', '0'"""
    return f'{int(minutes or 0) / 60:g}'


@register.filter
def dayname(day):
    return timegrid.DAYS[int(day)]


@register.simple_tag
def static_if_exists(*paths):
    """URL of the first static file that exists, or '' (so an optional image never breaks a page or the build)."""
    from django.contrib.staticfiles import finders
    from django.contrib.staticfiles.storage import staticfiles_storage
    for path in paths:
        try:
            if finders.find(path) or staticfiles_storage.exists(path):
                return staticfiles_storage.url(path)
        except Exception:
            continue
    return ''
