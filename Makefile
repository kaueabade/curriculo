IMAGE_NAME := resume-latex
TEX_FILE   := sourabh_bajaj_resume.tex

.DEFAULT_GOAL := help

help: ## Lista todos os alvos disponíveis
	@grep -E '^[a-zA-Z_-]+:.*?## .*$$' $(MAKEFILE_LIST) \
	    | awk 'BEGIN {FS = ":.*?## "}; {printf "  \033[36m%-20s\033[0m %s\n", $$1, $$2}'

podman-build: ## Constrói a imagem Podman com o TeX Live
	podman build -f Containerfile -t $(IMAGE_NAME) .

build: podman-build ## Compila o PDF do currículo via container Podman
	podman run --rm -i -v "$(PWD)":/data:Z $(IMAGE_NAME) $(TEX_FILE)

lint: ## Roda o ChkTeX sobre o .tex (precisa de chktex instalado localmente)
	chktex -l .chktexrc $(TEX_FILE)

clean: ## Remove os arquivos auxiliares gerados pelo pdflatex
	rm -f *.aux *.log *.out *.synctex.gz missfont.log

.PHONY: help podman-build build lint clean
