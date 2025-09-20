#!/usr/bin/env python3
"""
Script para executar os testes da API Calculadora localmente
"""

import subprocess
import sys

def executar_testes():
    """Executa todos os testes da API Calculadora"""
    
    print("Executando testes da API Calculadora Flask")
    print("=" * 50)
    
    # Comando para executar os testes
    comando = [
        "python", "-m", "pytest", 
        "tests/teste_calculadora.py", 
        "tests/teste_casos_extremos.py", 
        "-v"
    ]
    
    try:
        print("Executando:", " ".join(comando))
        resultado = subprocess.run(comando, check=True)
        print("\nTodos os testes passaram!")
        return True
        
    except subprocess.CalledProcessError as e:
        print(f"\nAlguns testes falharam! Código: {e.returncode}")
        return False
    except FileNotFoundError:
        print("pytest não encontrado. Execute: pip install pytest")
        return False

def executar_com_cobertura():
    """Executa testes com relatório de cobertura"""
    
    print("Executando testes com cobertura de código")
    print("=" * 50)
    
    comando = [
        "python", "-m", "pytest",
        "tests/teste_calculadora.py", 
        "tests/teste_casos_extremos.py",
        "--cov=app",
        "--cov-report=term-missing",
        "--cov-report=html"
    ]
    
    try:
        resultado = subprocess.run(comando, check=True)
        print("\nTestes executados com sucesso!")
        print("Relatório HTML gerado em: htmlcov/index.html")
        return True
        
    except subprocess.CalledProcessError as e:
        print(f"\nErro na execução! Código: {e.returncode}")
        return False

if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "--cobertura":
        sucesso = executar_com_cobertura()
    else:
        sucesso = executar_testes()
    
    sys.exit(0 if sucesso else 1)