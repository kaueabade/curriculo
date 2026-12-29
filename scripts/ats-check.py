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

A extração usa pdfminer.six pela severidade, ele entrega os defeitos sem
normalizar.
"""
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


def checar(caminho_pdf, caminho_tex):
    texto = extract_text(caminho_pdf)
    secoes = ler_secoes(caminho_tex)

    resultados = [
        checar_glifos_sem_mapeamento(texto),
        checar_acentos_decompostos(texto),
        checar_i_sem_ponto(texto),
        checar_secoes(texto, secoes),
        checar_hifenizacao(texto),
    ]

    return [falha for falha in resultados if falha is not None]


def main():
    if len(sys.argv) != 3:
        sys.exit("uso: ats-check.py <pdf> <tex>")

    caminho_pdf, caminho_tex = sys.argv[1], sys.argv[2]
    falhas = checar(caminho_pdf, caminho_tex)

    if not falhas:
        print(f"ats-check: {caminho_pdf} extrai limpo")
        return

    print(f"ats-check: {len(falhas)} problema(s) em {caminho_pdf}")
    for falha in falhas:
        print(f"  ✗ {falha}")
    sys.exit(1)


if __name__ == "__main__":
    main()
