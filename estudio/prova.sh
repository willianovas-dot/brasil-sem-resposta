#!/bin/bash
# Prova rápida: monta o roteiro, voz de rascunho, nota de SEO e folha de fotos em /tmp/prova/EP.jpg
# Uso: bash estudio/prova.sh EP...
mkdir -p /tmp/prova
for e in "$@"; do PYTHONPATH=estudio python3 "episodios/$e/escreve.py" && RAPIDO=1 python3 estudio/voz.py "episodios/$e" 2>/dev/null | head -1; python3 estudio/seo.py "episodios/$e"; python3 estudio/fotos.py "episodios/$e" "/tmp/prova/$e.jpg"; done
git checkout -q docs/seo.json
