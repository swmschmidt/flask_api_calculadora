#!/usr/bin/env python3
"""
Script para executar os testes da API Calculadora localmente
Criado por: Sistema de Testes Automatizado
Data: Setembro 2025
"""

import os
import sys
import subprocess
import argparse

def executar_testes(verbose=False, cobertura=False, arquivo_teste=None):
    """
    Executa os testes unitários da aplicação
    
    Args:
        verbose (bool): Se True, exibe saída detalhada
        cobertura (bool): Se True, gera relatório de cobertura
        arquivo_teste (str): Arquivo específico para testar (opcional)
    """
    # Comando base para pytest
    comando = ["python", "-m", "pytest"]
    
    # Adiciona o diretório de testes ou arquivo específico
    if arquivo_teste:
        comando.append(f"tests/{arquivo_teste}")
    else:
        comando.append("tests/")
    
    # Adiciona flags baseadas nos parâmetros
    if verbose:
        comando.extend(["-v", "--tb=short"])
    
    if cobertura:
        comando.extend([
            "--cov=app",
            "--cov-report=term-missing",
            "--cov-report=html",
            "--cov-fail-under=80"
        ])
    
    print(f"Executando: {' '.join(comando)}")
    print("-" * 50)
    
    try:
        resultado = subprocess.run(comando, check=True)
        print("\n✅ Todos os testes passaram com sucesso!")
        
        if cobertura:
            print("\n📊 Relatório de cobertura gerado em: htmlcov/index.html")
            
        return True
        
    except subprocess.CalledProcessError as e:
        print(f"\n❌ Falha nos testes! Código de saída: {e.returncode}")
        return False
    except FileNotFoundError:
        print("❌ Erro: pytest não encontrado. Instale com: pip install pytest pytest-cov")
        return False

def verificar_dependencias():
    """Verifica se as dependências necessárias estão instaladas"""
    try:
        import pytest
        import flask
        print("✅ Dependências verificadas com sucesso")
        return True
    except ImportError as e:
        print(f"❌ Dependência faltando: {e}")
        print("💡 Execute: pip install -r requirements.txt")
        return False

def main():
    """Função principal do script"""
    parser = argparse.ArgumentParser(description="Executor de testes para API Calculadora")
    
    parser.add_argument(
        "-v", "--verbose",
        action="store_true",
        help="Executa testes com saída detalhada"
    )
    
    parser.add_argument(
        "-c", "--cobertura",
        action="store_true",
        help="Gera relatório de cobertura de código"
    )
    
    parser.add_argument(
        "-t", "--teste",
        type=str,
        help="Executa apenas um arquivo de teste específico (ex: teste_calculadora.py)"
    )
    
    parser.add_argument(
        "--verificar-deps",
        action="store_true",
        help="Verifica se as dependências estão instaladas"
    )
    
    args = parser.parse_args()
    
    print("🧮 Teste da API Calculadora Flask")
    print("=" * 50)
    
    if args.verificar_deps:
        if verificar_dependencias():
            sys.exit(0)
        else:
            sys.exit(1)
    
    # Verifica dependências antes de executar testes
    if not verificar_dependencias():
        sys.exit(1)
    
    # Executa os testes
    sucesso = executar_testes(
        verbose=args.verbose,
        cobertura=args.cobertura,
        arquivo_teste=args.teste
    )
    
    sys.exit(0 if sucesso else 1)

if __name__ == "__main__":
    main()