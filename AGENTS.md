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
make build           # builda a imagem Podman e compila kaue_abade_curriculo.tex → .pdf
make preview         # roda o build e regera o PNG de pré-visualização a partir do PDF
make lint            # roda chktex -l .chktexrc sobre o .tex
make ats-check       # builda e verifica se o texto extraído do PDF sobrevive a um ATS
make clean           # remove arquivos auxiliares do pdflatex (.aux, .log, .out, .synctex.gz, missfont.log)
```

Build não tem dependência de sistema além do Podman. `make lint` precisa de
`chktex` instalado localmente (não faz parte da imagem Podman, que só compila).
`make preview` precisa de `pdftoppm` (pacote `poppler-utils`) local. `make
ats-check` precisa de `uv`, que resolve o `pdfminer.six` a partir do cabeçalho
PEP 723 do próprio script.

## Convenções específicas deste repositório

- Fonte: `tgpagella` (TeX Gyre Pagella, clone de Palatino) com
  `\usepackage[T1]{fontenc}`. A extração de texto do PDF limita a escolha, a fonte
  precisa ter **glifos acentuados precompostos** e **versalete real**.
  Sem a primeira, cada acento vira um glifo separado e `ção` sai do extrator como
  `c`+cedilha e `í` como `ı`+agudo.
  Sem a segunda, o `\scshape` dos títulos escala maiúsculas e o extrator quebra a
  palavra em `F ORMAÇÃO`.
- Intervalos de data usam en-dash espaçado (`--`) — é o estilo tipográfico
  correto para esse caso, não "corrigir" para hífen simples mesmo que o
  ChkTeX reclame (ver regra 8 em `.chktexrc`).
- Comandos de macro do próprio template (`\resumeSubHeadingListStart`,
  `\raggedright`, etc.) não recebem chaves coladas ao nome — por isso a
  regra 1 do ChkTeX ("Command terminated with space") é suprimida.

## Gotchas conhecidos

- **CI (`ci.yml`, PR contra `master`) e CD (`cd.yml`, push em `master`) rodam o
  mesmo pipeline de verificação, mas só o CD commita.** Em PR o checkout é um
  merge commit em detached HEAD, sem branch para onde fazer push, então o CI
  só publica `.pdf`/`-preview.png` como artefato do workflow. Não commitar
  manualmente esses arquivos após editar o `.tex` — deixe o CD fazer isso no
  merge, para evitar divergência entre o `.tex` e o que está publicado.
- O lint roda **antes** do build nos dois workflows: um aviso do ChkTeX sai com
  código 2 e aborta o job, então nada é compilado nem commitado enquanto o
  `.tex` não estiver limpo.
- O setup do TeX Live (cache, instalação, PATH, pacotes, `poppler-utils`) vive
  na composite action `.github/actions/setup-texlive`, compartilhada pelos
  dois workflows. Mudança no ambiente de build vai lá, não nos workflows —
  caso contrário CI e CD passam a compilar em ambientes diferentes.
- **Há duas listas de dependências do TeX, e elas não se conversam.** O build
  local usa os pacotes `apk` declarados no `Containerfile` (Alpine); o CI/CD
  usa os pacotes `tlmgr` declarados em `.github/texlive.packages`. Ao adicionar
  um `\usepackage` no preâmbulo, atualizar as duas — só o build local passar
  não garante que o CI compile.
- O cache do TeX Live tem como chave o hash de `texlive.profile` +
  `texlive.packages`. Editar qualquer um dos dois invalida o cache e a próxima
  execução reinstala a distribuição do zero (alguns minutos a mais).
- **Todo ícone da FontAwesome precisa de um `\pdfglyphtounicode`.** A fonte não
  traz mapeamento próprio, então sem a declaração o extrator inventa um caractere
  no meio da linha. Ao acrescentar um `\fa...`, descobrir o nome do glifo
  (`mutool show <pdf> | grep CharSet`) e declará-lo.
- `.chktexrc` documenta, em comentário, por que cada regra é suprimida — não
  remover uma supressão sem entender a justificativa ali descrita.

## Estrutura

```text
kaue_abade_curriculo.tex          # fonte do currículo — único arquivo de conteúdo
scripts/ats-check.py              # checa a extração de texto do PDF (alvo `make ats-check`)
kaue_abade_curriculo-preview.png  # screenshot usada no README, gerada a partir do PDF
Containerfile                     # imagem Alpine + TeX Live usada para compilar
Makefile                          # alvos de build/preview/lint/clean
.chktexrc                         # supressões de avisos do ChkTeX específicas deste template
.github/workflows/ci.yml          # CI: PR contra master — lint → build → ats-check → preview → artefatos (não commita)
.github/workflows/cd.yml          # CD: push em master — lint → build → ats-check → preview → commit dos artefatos
.github/actions/setup-texlive/    # composite action com o setup do TeX Live, compartilhada pelos dois workflows
.github/texlive.profile           # perfil do tlmgr usado pelo CI/CD (scheme-infraonly, sem docs/fontes)
.github/texlive.packages          # pacotes do TeX Live instalados pelo CI/CD, um por linha
```

## Para ferramentas de IA

- Antes de editar o `.tex`, rodar `make lint` se `chktex` estiver disponível
  localmente.
- Mudanças de conteúdo (dados do currículo) são de propriedade do autor; a
  licença MIT do repositório cobre apenas o template/formato (ver `LICENSE`).
