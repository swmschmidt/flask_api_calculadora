"""
Configuração global do pytest para os testes da API Calculadora
"""

import sys
import os
import pytest

# Adiciona o diretório raiz ao Python path
root_dir = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, root_dir)

@pytest.fixture
def client():
    """Fixture que fornece um cliente de teste Flask"""
    from app.app import app
    
    app.config['TESTING'] = True
    with app.test_client() as client:
        yield client

@pytest.fixture
def app_context():
    """Fixture que fornece o contexto da aplicação Flask"""
    from app.app import app
    
    with app.app_context():
        yield app