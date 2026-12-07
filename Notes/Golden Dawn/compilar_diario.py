#!/usr/bin/env python3
"""
Script de Compilação de Diário Mágico
-------------------------------------
Este script percorre os arquivos Markdown (.md) de anotações diárias em um repositório,
ordena-os cronologicamente e compila tudo em um único arquivo .md formatado para
envio e avaliação do mestre.

Como usar:
1. Coloque este script na raiz do seu repositório de práticas.
2. Execute no terminal:
   python compilar_diario.py

Opções avançadas:
- Especificar pasta de origem: python compilar_diario.py --pasta diario
- Especificar arquivo de saída: python compilar_diario.py --saida relatorio_mestre.md
"""

import os
import re
import argparse
from pathlib import Path

def extrair_data_arquivo(filepath):
    """
    Tenta extrair a data no formato YYYY-MM-DD do nome do arquivo ou do primeiro título.
    """
    filename = filepath.name
    # Procura por padrão de data YYYY-MM-DD no nome do arquivo
    match = re.search(r'(\d{4}-\d{2}-\d{2})', filename)
    if match:
        return match.group(1)
    
    # Se não encontrar no nome, lê as primeiras linhas do arquivo
    try:
        with open(filepath, 'r', encoding='utf-8') as f:
            for _ in range(10):
                line = f.readline()
                match = re.search(r'(\d{4}-\d{2}-\d{2})', line)
                if match:
                    return match.group(1)
    except Exception:
        pass
        
    return filename  # fallback para o nome do arquivo se não achar data

def compilar_diario(diretorio_origem, arquivo_saida):
    origem = Path(diretorio_origem)
    saida = Path(arquivo_saida)
    
    if not origem.exists():
        print(f"Erro: O diretório '{diretorio_origem}' não foi encontrado.")
        return

    # Busca todos os arquivos .md (ignorando o arquivo de saída e templates)
    arquivos_md = []
    for file in origem.rglob("*.md"):
        # Ignora arquivos compilados anteriores, templates ou o próprio arquivo de saída
        if file.resolve() == saida.resolve():
            continue
        if "template" in file.name.lower() or "compilado" in file.name.lower() or "readme" in file.name.lower():
            continue
        arquivos_md.append(file)
        
    if not arquivos_md:
        print("Nenhum arquivo .md de diário encontrado para compilar.")
        return

    # Ordena os arquivos pela data extraída (ou nome)
    arquivos_md.sort(key=extrair_data_arquivo)

    print(f"Encontrados {len(arquivos_md)} arquivos de registro.")
    print("Compilando...")

    conteudo_compilado = []
    conteudo_compilado.append("# Compilado de Práticas Mágicas\n")
    conteudo_compilado.append("> Arquivo gerado para revisão e acompanhamento do mestre.\n\n---\n")

    for file in arquivos_md:
        try:
            with open(file, 'r', encoding='utf-8') as f:
                texto = f.read().strip()
                if texto:
                    conteudo_compilado.append(texto)
                    conteudo_compilado.append("\n\n---\n\n")
        except Exception as e:
            print(f"Aviso: Não foi possível ler o arquivo {file}: {e}")

    with open(saida, 'w', encoding='utf-8') as f:
        f.write('\n'.join(conteudo_compilado))

    print(f"Sucesso! Todos os registros foram compilados em: {saida.resolve()}")

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Compila diários em Markdown em um único arquivo.")
    parser.add_argument("--pasta", default=".", help="Diretório onde estão as notas (padrão: raiz '.')")
    parser.add_argument("--saida", default="diario_compilado_mestre.md", help="Nome do arquivo de saída (padrão: diario_compilado_mestre.md)")
    
    args = parser.parse_args()
    compilar_diario(args.pasta, args.saida)
