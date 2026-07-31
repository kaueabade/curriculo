# AGENTS.md

This file provides guidance to agentic AI when working with code in this repository.

## Visão geral

**Nome:** `resume`
**Responsabilidade:** currículo em LaTeX de página e coluna única, compilado para PDF via container/pdflatex.
**Dono:** Kauê Abade — fork pessoal do template do [Sourabh Bajaj](https://github.com/sb2nov/resume), com layout inspirado no template da [Harshi](https://github.com/harshibar/resume).

## Como rodar / testar / construir

Comandos via Makefile:

```bash
make                 # lista alvos disponíveis
make build           # builda a imagem Podman e compila sourabh_bajaj_resume.tex → .pdf
make lint            # roda chktex -l .chktexrc sobre o .tex
make clean           # remove arquivos auxiliares do pdflatex (.aux, .log, .out, .synctex.gz, missfont.log)
```

Build não tem dependência de sistema além do Podman. `make lint` precisa de
`chktex` instalado localmente (não faz parte da imagem Podman, que só compila).

## Estrutura

```
sourabh_bajaj_resume.tex   # fonte do currículo — único arquivo de conteúdo
resume_preview.png         # screenshot usada no README
Containerfile              # imagem Alpine + TeX Live usada para compilar
Makefile                   # alvos de build/lint/clean
.chktexrc                  # supressões de avisos do ChkTeX específicas deste template
.github/workflows/         # CI: recompila o PDF a cada push/PR em master e commita o resultado
```

## Convenções específicas deste repositório

- Fonte: `mathpazo`. Títulos de seção em negrito, sem marcador/tópico antes do nome.
- Intervalos de data usam en-dash espaçado (`--`) — é o estilo tipográfico
  correto para esse caso, não "corrigir" para hífen simples mesmo que o
  ChkTeX reclame (ver regra 8 em `.chktexrc`).
- Comandos de macro do próprio template (`\resumeSubHeadingListStart`,
  `\raggedright`, etc.) não recebem chaves coladas ao nome — por isso a
  regra 1 do ChkTeX ("Command terminated with space") é suprimida.

## Gotchas conhecidos

- O workflow `.github/workflows/docker-image.yml` recompila o PDF e faz commit
  automático do resultado a cada push/PR em `master`. Não é necessário (nem
  desejável) commitar manualmente o `.pdf` após editar o `.tex` — deixe o CI
  fazer isso, para evitar divergência entre o `.tex` e o `.pdf` publicado.
- `.chktexrc` documenta, em comentário, por que cada regra é suprimida — não
  remover uma supressão sem entender a justificativa ali descrita.

## Para ferramentas de IA

- Antes de editar o `.tex`, rodar `make lint` se `chktex` estiver disponível
  localmente.
- Não commitar manualmente os artefatos gerados pelo pdflatex — o CI cuida disso.
- Mudanças de conteúdo (dados do currículo) são de propriedade do autor; a
  licença MIT do repositório cobre apenas o template/formato (ver `LICENSE`).
