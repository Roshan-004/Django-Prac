from django import template
register = template.Library()

def swap(value):
    return value.swapcase()

def remove(value,arg):
    return value.replace(arg,'')

register.filter('swapcase',swap)

register.filter('remove',remove)