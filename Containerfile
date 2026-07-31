FROM alpine:3.23

RUN --mount=type=cache,target=/var/cache/apk \
    apk add --no-cache texlive texlive-luatex texmf-dist-latexextra \
    texmf-dist-fontsrecommended texmf-dist-fontsextra

WORKDIR /data
VOLUME ["/data"]

ENTRYPOINT ["pdflatex"]
