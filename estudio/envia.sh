#!/bin/bash
# Envia um Short pronto ao repositório e manda gravar na nuvem. No fim ele aparece na tela Aprovar do app. NÃO publica nada.
# Uso: bash estudio/envia.sh "Nome do tema" EP
set -e
R=willianovas-dot/brasil-sem-resposta; NOME="$1"; EP="$2"
git add -A; git diff --cached --quiet || git commit -qm "Short: $NOME

Co-Authored-By: Claude Opus 5.6 <noreply@anthropic.com>"
for n in 1 2 3 4 5; do
  git pull -q --rebase && python3 estudio/tema.py "$NOME=$EP" && git add docs/temas.json && { git diff --cached --quiet || git commit -qm "Fila: $NOME em produção"; } && git push -q && break
  [ $n = 5 ] && { echo "não consegui enviar"; exit 1; }; sleep $((RANDOM % 5 + 2))
done
gh api -X POST "repos/$R/actions/workflows/gravar.yml/dispatches" -f ref=main -f "inputs[episodio]=$EP" -f "inputs[maquinas]=4" -f "inputs[formato]=curto"; echo "gravando $EP"
