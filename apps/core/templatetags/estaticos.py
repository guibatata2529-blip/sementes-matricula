"""Tag {% static_versao %}: como {% static %}, mas sem cache velho no desenvolvimento.

Em produção o WhiteNoise já coloca um hash no nome do arquivo (estilo.abc123.css),
então a tag apenas repassa para o {% static %}. No desenvolvimento o nome não
muda e o navegador continua usando o CSS/JS antigo depois de uma alteração;
por isso acrescentamos "?v=<data de modificação>" ao endereço.
"""
from pathlib import Path

from django import template
from django.conf import settings
from django.contrib.staticfiles import finders
from django.templatetags.static import static

register = template.Library()


@register.simple_tag
def static_versao(caminho):
    url = static(caminho)
    if not settings.DEBUG:
        return url
    arquivo = finders.find(caminho)
    if not arquivo:
        return url
    return f"{url}?v={int(Path(arquivo).stat().st_mtime)}"
