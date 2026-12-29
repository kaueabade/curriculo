#!/usr/bin/env -S uv run --script
# /// script
# requires-python = ">=3.9"
# dependencies = ["pdfminer.six"]
# ///
r"""Verifica se o texto extraído do PDF sobrevive a um parser de ATS.

Reprova quando a extração traz glifo sem mapeamento Unicode, acento como marca
combinante, i sem ponto seguido de acento, título de seção partido ou palavra
quebrada por hifenização. Os títulos esperados vêm dos `\section` do .tex, de
modo que o check acompanha mudanças de conteúdo sem manutenção.

Opcionalmente, reprova também acima de um número de páginas (`--max-paginas`) ou
quando falta uma palavra-chave (`--keywords`).

A extração usa pdfminer.six pela severidade, ele entrega os defeitos sem
normalizar.
"""
import argparse
import re
import sys
import unicodedata

try:
    from pdfminer.high_level import extract_text
except ImportError:
    sys.exit("ats-check: rode via 'uv run scripts/ats-check.py' para que "
             "as dependências declaradas no cabeçalho sejam resolvidas")

# Acentuação do português e pontuação tipográfica usada no currículo, qualquer
# caractere fora disso pode ser glifo sem mapeamento Unicode
PERMITIDOS = set("áàâãéêíóôõúüçÁÀÂÃÉÊÍÓÔÕÚÜÇ–—‘’“”…°º•◦·")

# Vogal sem ponto, usada pelo TeX como base de acento composto. Combinada com um
# acento, não há forma de normalização Unicode que a recomponha na letra certa
I_SEM_PONTO = "\u0131"


def ler_secoes(caminho_tex):
    with open(caminho_tex, encoding="utf-8") as arquivo:
        fonte = arquivo.read()

    return re.findall(r"\\section\{([^}]*)\}", fonte)


def formatar_caractere(caractere):
    return f"{caractere!r} (U+{ord(caractere):04X})"


def checar_glifos_sem_mapeamento(texto):
    suspeitos = set()
    for caractere in texto:
        if ord(caractere) > 127 and caractere not in PERMITIDOS:
            suspeitos.add(caractere)

    if not suspeitos:
        return None

    listados = ", ".join(formatar_caractere(c) for c in sorted(suspeitos))
    return f"glifo sem mapeamento Unicode: {listados}"


def checar_acentos_decompostos(texto):
    combinantes = set()
    for caractere in texto:
        if unicodedata.combining(caractere):
            combinantes.add(caractere)

    if not combinantes:
        return None

    listados = ", ".join(formatar_caractere(c) for c in sorted(combinantes))
    return f"acento como marca combinante (texto em NFD): {listados}"


def checar_i_sem_ponto(texto):
    if I_SEM_PONTO not in texto:
        return None

    return ("i sem ponto seguido de acento, nenhuma normalização Unicode "
            "recompõe essa forma")


def checar_secoes(texto, secoes):
    ausentes = []
    for titulo in secoes:
        if titulo not in texto:
            ausentes.append(titulo)

    if not ausentes:
        return None

    listados = ", ".join(repr(titulo) for titulo in ausentes)
    return f"seção não sai íntegra na extração: {listados}"


def checar_hifenizacao(texto):
    quebradas = []
    for inicio, fim in re.findall(r"(\w+)-\n(\w+)", texto):
        quebradas.append(f"{inicio}-{fim}")

    if not quebradas:
        return None

    return "palavra partida por hifenização: " + ", ".join(quebradas)


def checar_paginas(texto, maximo):
    # O pdfminer encerra cada página com um form feed
    paginas = texto.count("\f")
    if maximo is None or paginas <= maximo:
        return None

    return f"documento com {paginas} páginas, o limite é {maximo}"


def normalizar(texto):
    texto = unicodedata.normalize("NFC", texto).casefold()
    # A quebra de linha após hífen ou barra não separa o termo ("SD-\nWAN")
    texto = re.sub(r"([-/])\s*\n\s*", r"\1", texto)

    return " ".join(texto.split())


def contem_keyword(texto_normalizado, keyword):
    # `\b` não serve de fronteira para termos como "C++", os símbolos no lookahead
    # impedem que "C" case com "C++" ou "C#"
    termo = re.escape(normalizar(keyword))

    return re.search(rf"(?<!\w){termo}(?![\w+#])", texto_normalizado) is not None


def checar_keywords(texto, keywords):
    normalizado = normalizar(texto)
    ausentes = []
    for keyword in keywords:
        if not contem_keyword(normalizado, keyword):
            ausentes.append(keyword)

    if not ausentes:
        return None

    return "palavra-chave ausente: " + ", ".join(ausentes)


def checar(caminho_pdf, caminho_tex, max_paginas=None, keywords=()):
    texto = extract_text(caminho_pdf)
    secoes = ler_secoes(caminho_tex)

    resultados = [
        checar_glifos_sem_mapeamento(texto),
        checar_acentos_decompostos(texto),
        checar_i_sem_ponto(texto),
        checar_secoes(texto, secoes),
        checar_hifenizacao(texto),
        checar_paginas(texto, max_paginas),
        checar_keywords(texto, keywords),
    ]

    return [falha for falha in resultados if falha is not None]


def separar_keywords(valor):
    return [termo.strip() for termo in valor.split(",") if termo.strip()]


def ler_argumentos():
    parser = argparse.ArgumentParser(prog="ats-check.py")
    parser.add_argument("pdf")
    parser.add_argument("tex")
    parser.add_argument("--max-paginas", type=int, metavar="N")
    parser.add_argument("--keywords", type=separar_keywords, default=[],
                        metavar="A,B", help="termos obrigatórios, separados por vírgula")

    return parser.parse_args()


def main():
    args = ler_argumentos()
    caminho_pdf = args.pdf
    falhas = checar(caminho_pdf, args.tex, args.max_paginas, args.keywords)

    if not falhas:
        print(f"ats-check: {caminho_pdf} extrai limpo")
        return

    print(f"ats-check: {len(falhas)} problema(s) em {caminho_pdf}")
    for falha in falhas:
        print(f"  ✗ {falha}")
    sys.exit(1)


if __name__ == "__main__":
    main()
