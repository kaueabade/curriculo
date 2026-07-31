# Containerfile
#
# Imagem de build: apenas TeX Live sobre Alpine, usada para compilar o .tex
# em PDF (`make build`). Não há stage de runtime/deploy — este container
# nunca roda em produção, só monta o repositório em /data e executa pdflatex.

FROM alpine:3.21

RUN apk add --no-cache \
    texlive texlive-luatex texmf-dist-latexextra texmf-dist-fontsrecommended texmf-dist-fontsextra

WORKDIR /data
VOLUME ["/data"]
