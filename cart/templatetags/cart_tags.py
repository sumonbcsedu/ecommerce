from django import template
from django.template.defaultfilters import stringfilter

register = template.Library()

@register.filter
@stringfilter
def get_item(dictionary, key):
    return dictionary.get(key)

@register.filter(name='split')
@stringfilter
def split(value, key):
    """
    Splits a string value by the given key/delimiter argument.
    Usage: {{ text|split:"," }}
    """
    return value.split(key)