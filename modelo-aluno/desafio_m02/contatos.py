"""Funções do gerenciador de contatos (Desafio do Módulo 02)."""
import json
from pathlib import Path

ARQUIVO = Path("contatos.json")


def carregar_contatos():
    if ARQUIVO.exists():
        return json.loads(ARQUIVO.read_text(encoding="utf-8"))
    return []


def salvar_contatos(contatos):
    ARQUIVO.write_text(
        json.dumps(contatos, ensure_ascii=False, indent=2),
        encoding="utf-8",
    )


def listar_contatos(contatos):
    organizados = sorted(contatos, key=lambda contato: contato["nome"].casefold())

    if not organizados:
        print("\nSua lista de contatos está vazia.")
        return

    print("\n--- Contatos em ordem alfabética ---")
    for contato in organizados:
        print(f'{contato["nome"]} — {contato["telefone"]}')


def adicionar_contato(contatos):
    nome = input("Nome: ").strip()
    telefone = input("Telefone: ").strip()

    if not nome or not telefone:
        print("Nome e telefone são obrigatórios.")
        return

    contatos.append({"nome": nome, "telefone": telefone})
    salvar_contatos(contatos)
    print(f"Contato de {nome} adicionado!")


def buscar_contato(contatos):
    busca = input("Nome para buscar: ").strip().casefold()

    resultados = [
        contato for contato in contatos
        if busca in contato["nome"].casefold()
    ]

    if resultados:
        for contato in sorted(resultados, key=lambda c: c["nome"].casefold()):
            print(f'{contato["nome"]} — {contato["telefone"]}')
    else:
        print("Nenhum contato encontrado.")


def remover_contato(contatos):
    nome = input("Nome do contato para remover: ").strip().case

