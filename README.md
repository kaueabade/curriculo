# Currículo

Um currículo de página e coluna única. Usa os templates e fontes base do LaTeX para facilitar o uso e a instalação ao atualizar o currículo. As diferentes seções são documentadas e comandos personalizados são usados para manter a formatação consistente. As três seções principais do currículo são formação acadêmica, experiência profissional e projetos.

## Motivação

Criei este fork do template do [Sourabh](https://github.com/sb2nov/resume) para realizar mudanças ao layout com base no template da [Harshi](https://github.com/harshibar/resume).

## Comandos

Build via Podman, orquestrado pelo Makefile:

```sh
make            # lista todos os alvos disponíveis
make build      # builda a imagem Podman e compila o PDF
make preview    # roda o build e regera o PNG de pré-visualização
make lint       # roda o ChkTeX sobre o .tex (requer chktex instalado localmente)
make clean      # remove os arquivos auxiliares gerados pelo pdflatex
```

## Pré-visualização

![Captura de tela do currículo](/kaue_abade_curriculo-preview.png)

## Licença

O formato é MIT, mas todos os dados são de minha propriedade.
