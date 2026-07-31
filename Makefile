IMAGE_NAME := resume-latex
TEX_FILE   := sourabh_bajaj_resume.tex

.DEFAULT_GOAL := help

help: ## Lista todos os alvos disponíveis
	@grep -E '^[a-zA-Z_-]+:.*?## .*$$' $(MAKEFILE_LIST) \
	    | awk 'BEGIN {FS = ":.*?## "}; {printf "  \033[36m%-20s\033[0m %s\n", $$1, $$2}'

docker-build: ## Constrói a imagem Docker com o TeX Live
	docker build -f Containerfile -t $(IMAGE_NAME) .

build: docker-build ## Compila o PDF do currículo via container Docker
	docker run --rm -i -v "$(PWD)":/data $(IMAGE_NAME) pdflatex $(TEX_FILE)

lint: ## Roda o ChkTeX sobre o .tex (precisa de chktex instalado localmente)
	chktex -l .chktexrc $(TEX_FILE)

clean: ## Remove os arquivos auxiliares gerados pelo pdflatex
	rm -f *.aux *.log *.out *.synctex.gz missfont.log

.PHONY: help docker-build build lint clean
