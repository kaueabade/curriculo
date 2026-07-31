# Currículo

Um currículo de página e coluna única. Usa os templates e fontes base do LaTeX para facilitar o uso e a instalação ao atualizar o currículo. As diferentes seções são documentadas e comandos personalizados são usados para manter a formatação consistente. As três seções principais do currículo são formação acadêmica, experiência profissional e projetos.

## Motivação

Criei este fork do template do [Sourabh](https://github.com/sb2nov/resume) para realizar mudanças ao layout com base no template da [Harshi](https://github.com/harshibar/resume).

## Build usando Docker

```sh
docker build -t latex .
docker run --rm -i -v "$PWD":/data latex pdflatex sourabh_bajaj_resume.tex
```

## Pré-visualização

![Captura de tela do currículo](/resume_preview.png)

## Licença

O formato é MIT, mas todos os dados são de minha propriedade.
