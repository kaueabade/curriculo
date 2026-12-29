IMAGE_NAME  := latex
FILE_NAME   := kaue_abade_curriculo
PREVIEW_DPI := 400

.DEFAULT_GOAL := help

help: ## Lista todos os alvos disponíveis
	@grep -E '^[a-zA-Z_-]+:.*?## .*$$' $(MAKEFILE_LIST) \
	    | awk 'BEGIN {FS = ":.*?## "}; {printf "  \033[36m%-20s\033[0m %s\n", $$1, $$2}'

podman-build: ## Constrói a imagem Podman com o TeX Live
	podman build -f Containerfile -t $(IMAGE_NAME) .

build: podman-build ## Compila o PDF do currículo via container Podman
	podman run --rm -i -v "$(PWD)":/data:Z $(IMAGE_NAME) "$(FILE_NAME).tex"

preview: build ## Regera o PNG de pré-visualização a partir da 1ª página do PDF
	pdftoppm -png -r "$(PREVIEW_DPI)" -singlefile "$(FILE_NAME).pdf" "$(FILE_NAME)-preview"

lint: ## Roda o ChkTeX sobre o .tex (precisa de chktex instalado localmente)
	chktex -l .chktexrc "$(FILE_NAME).tex"

ats-check: build ## Verifica se o texto extraído do PDF sobrevive a um ATS (precisa de uv)
	uv run scripts/ats-check.py "$(FILE_NAME).pdf" "$(FILE_NAME).tex"

clean: ## Remove os arquivos auxiliares gerados pelo pdflatex
	rm -f *.aux *.log *.out *.synctex.gz missfont.log

.PHONY: help podman-build build preview lint ats-check clean
