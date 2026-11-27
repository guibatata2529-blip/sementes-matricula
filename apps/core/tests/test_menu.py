"""O menu marca o item da página em que a pessoa está."""
import pytest
from django.urls import reverse


@pytest.mark.parametrize(
    ("rota", "ativo"),
    [
        ("relatorios:painel", "painel"),
        ("matriculas:matricula_pendentes", "pendentes"),
        ("matriculas:matricula_lista", "matriculas"),
        ("cadastros:crianca_lista", "criancas"),
        ("cadastros:responsavel_lista", "responsaveis"),
        ("cadastros:bairro_lista", "bairros"),
        ("contas:usuario_lista", "usuarios"),
    ],
)
def test_menu_marca_pagina_atual(cliente_admin, rota, ativo):
    resposta = cliente_admin.get(reverse(rota))
    assert resposta.status_code == 200
    assert resposta.context["menu_ativo"] == ativo
    assert resposta.content.decode().count('aria-current="page"') == 1


def test_submenu_administracao_fica_destacado(cliente_admin):
    resposta = cliente_admin.get(reverse("cadastros:bairro_lista"))
    assert resposta.context["menu_administracao_ativo"] is True


def test_menu_publico_marca_privacidade(client, db):
    resposta = client.get(reverse("core:privacidade"))
    assert resposta.context["menu_ativo"] == "privacidade"
    assert 'aria-current="page"' in resposta.content.decode()
