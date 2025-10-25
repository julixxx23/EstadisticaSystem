from django import template

register = template.Library()


@register.filter(name='get_item')
def get_item(obj, key):
    """
    Filtro personalizado para acceder a items de diccionarios/Series
    con claves que contienen caracteres especiales
    """
    try:
        return obj[key]
    except (KeyError, TypeError, AttributeError):
        return ''
