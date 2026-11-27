"""Variáveis disponíveis em todos os templates."""
from django.conf import settings

from apps.contas.perfis import eh_administrador, eh_equipe
from apps.matriculas.models import Matricula

# Qual item do menu corresponde a cada rota: (namespace, prefixo do nome).
# A primeira regra que casar vence, por isso "matricula_pendentes" vem antes
# de "matricula".
MENU_POR_ROTA = [
    ("relatorios", "", "painel"),
    ("matriculas", "matricula_pendentes", "pendentes"),
    ("matriculas", "matricula", "matriculas"),
    ("matriculas", "atividade", "atividades"),
    ("cadastros", "crianca", "criancas"),
    ("cadastros", "responsavel", "responsaveis"),
    ("cadastros", "bairro", "bairros"),
    ("contas", "usuario", "usuarios"),
    ("contas", "trocar_senha", "conta"),
    ("contas", "login", "entrar"),
    ("matricula_publica", "", "matricula_publica"),
    ("core", "privacidade", "privacidade"),
]

# Itens que ficam dentro do submenu "Administração".
MENU_ADMINISTRACAO = {"atividades", "bairros", "usuarios"}


def menu_ativo(request):
    """Devolve o nome do item do menu da página atual (ou "")."""
    rota = getattr(request, "resolver_match", None)
    if rota is None:
        return ""
    for namespace, prefixo, item in MENU_POR_ROTA:
        if rota.namespace == namespace and (rota.url_name or "").startswith(prefixo):
            return item
    return ""


def area_interna(request):
    """Informa o perfil do usuário e o total de matrículas pendentes."""
    usuario = getattr(request, "user", None)
    equipe = eh_equipe(usuario)
    ativo = menu_ativo(request)
    contexto = {
        "nome_ong": settings.NOME_ONG,
        "eh_equipe": equipe,
        "eh_administrador": eh_administrador(usuario),
        "menu_ativo": ativo,
        "menu_administracao_ativo": ativo in MENU_ADMINISTRACAO,
    }
    if equipe:
        contexto["total_pendentes"] = Matricula.objects.filter(
            status=Matricula.Status.PENDENTE
        ).count()
    return contexto
