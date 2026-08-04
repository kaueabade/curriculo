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
make clean           # remove arquivos auxiliares do pdflatex (.aux, .log, .out, .synctex.gz, missfont.log)
```

Build não tem dependência de sistema além do Podman. `make lint` precisa de
`chktex` instalado localmente (não faz parte da imagem Podman, que só compila).
`make preview` precisa de `pdftoppm` (pacote `poppler-utils`) local.

## Estrutura

```
kaue_abade_curriculo.tex          # fonte do currículo — único arquivo de conteúdo
kaue_abade_curriculo-preview.png  # screenshot usada no README, gerada a partir do PDF
Containerfile                     # imagem Alpine + TeX Live usada para compilar
Makefile                          # alvos de build/preview/lint/clean
.chktexrc                         # supressões de avisos do ChkTeX específicas deste template
.github/workflows/ci.yml          # CI: lint → build → preview (push/PR em master) → commit (só push em master)
.github/texlive.profile           # perfil do tlmgr usado pelo CI (scheme-infraonly, sem docs/fontes)
.github/texlive.packages          # pacotes do TeX Live instalados pelo CI, um por linha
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

- O workflow `.github/workflows/ci.yml` roda ChkTeX, recompila o PDF e regera o
  PNG de pré-visualização a cada push em `master` e a cada PR aberto contra
  `master`. O **commit automático** dos dois artefatos, porém, só acontece no
  push em `master` (`github.event_name == 'push'`): em PR o checkout é um merge
  commit em detached HEAD, sem branch para onde fazer push. Não é necessário
  (nem desejável) commitar manualmente o `.pdf` ou o `-preview.png` após editar
  o `.tex` — deixe o CI fazer isso no merge, para evitar divergência entre o
  `.tex` e o que está publicado.
- O lint roda **antes** do build no CI: um aviso do ChkTeX sai com código 2 e
  aborta o job, então nada é compilado nem commitado enquanto o `.tex` não
  estiver limpo.
- **Há duas listas de dependências do TeX, e elas não se conversam.** O build
  local usa os pacotes `apk` declarados no `Containerfile` (Alpine); o CI usa os
  pacotes `tlmgr` declarados em `.github/texlive.packages`. Ao adicionar um
  `\usepackage` no preâmbulo, atualizar as duas — só o build local passar não
  garante que o CI compile.
- O cache do TeX Live no CI tem como chave o hash de `texlive.profile` +
  `texlive.packages`. Editar qualquer um dos dois invalida o cache e a próxima
  execução reinstala a distribuição do zero (alguns minutos a mais).
- `.chktexrc` documenta, em comentário, por que cada regra é suprimida — não
  remover uma supressão sem entender a justificativa ali descrita.

## Para ferramentas de IA

- Antes de editar o `.tex`, rodar `make lint` se `chktex` estiver disponível
  localmente.
- Não commitar manualmente os artefatos gerados pelo pdflatex — o CI cuida disso.
- Mudanças de conteúdo (dados do currículo) são de propriedade do autor; a
  licença MIT do repositório cobre apenas o template/formato (ver `LICENSE`).
