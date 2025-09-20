"""
Testes unitários para a API Calculadora Flask
Criado por: Sistema de Testes Automatizado
Data: Setembro 2025
"""

import unittest
import json
import sys
import os

# Adiciona o diretório raiz ao path para importar a aplicação
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

try:
    from app.app import app
except ImportError:
    # Fallback para quando executado diretamente do diretório raiz
    sys.path.insert(0, os.getcwd())
    from app.app import app


class TesteCalculadora(unittest.TestCase):
    """Classe de teste para a API de Calculadora Flask"""
    
    def setUp(self):
        """Configuração inicial para cada teste"""
        self.app = app.test_client()
        self.app.testing = True
    
    def teste_soma_numeros_positivos(self):
        """Testa a operação de soma com números positivos"""
        resposta = self.app.get('/api/somar/5/3')
        dados = json.loads(resposta.data)
        
        self.assertEqual(resposta.status_code, 200)
        self.assertEqual(dados['operacao'], 'somar')
        self.assertEqual(dados['a'], 5.0)
        self.assertEqual(dados['b'], 3.0)
        self.assertEqual(dados['resultado'], 8.0)
    
    def teste_soma_numeros_decimais(self):
        """Testa a operação de soma com números decimais"""
        resposta = self.app.get('/api/somar/2.5/1.5')
        dados = json.loads(resposta.data)
        
        self.assertEqual(resposta.status_code, 200)
        self.assertEqual(dados['resultado'], 4.0)
    
    def teste_soma_numeros_negativos(self):
        """Testa a operação de soma com números negativos"""
        resposta = self.app.get('/api/somar/-5/3')
        dados = json.loads(resposta.data)
        
        self.assertEqual(resposta.status_code, 200)
        self.assertEqual(dados['resultado'], -2.0)
    
    def teste_subtracao_numeros_positivos(self):
        """Testa a operação de subtração com números positivos"""
        resposta = self.app.get('/api/subtrair/10/4')
        dados = json.loads(resposta.data)
        
        self.assertEqual(resposta.status_code, 200)
        self.assertEqual(dados['operacao'], 'subtrair')
        self.assertEqual(dados['a'], 10.0)
        self.assertEqual(dados['b'], 4.0)
        self.assertEqual(dados['resultado'], 6.0)
    
    def teste_subtracao_numeros_decimais(self):
        """Testa a operação de subtração com números decimais"""
        resposta = self.app.get('/api/subtrair/7.5/2.3')
        dados = json.loads(resposta.data)
        
        self.assertEqual(resposta.status_code, 200)
        self.assertAlmostEqual(dados['resultado'], 5.2, places=1)
    
    def teste_subtracao_resultado_negativo(self):
        """Testa a operação de subtração com resultado negativo"""
        resposta = self.app.get('/api/subtrair/3/8')
        dados = json.loads(resposta.data)
        
        self.assertEqual(resposta.status_code, 200)
        self.assertEqual(dados['resultado'], -5.0)
    
    def teste_multiplicacao_numeros_positivos(self):
        """Testa a operação de multiplicação com números positivos"""
        resposta = self.app.get('/api/multiplicar/4/5')
        dados = json.loads(resposta.data)
        
        self.assertEqual(resposta.status_code, 200)
        self.assertEqual(dados['operacao'], 'multiplicar')
        self.assertEqual(dados['a'], 4.0)
        self.assertEqual(dados['b'], 5.0)
        self.assertEqual(dados['resultado'], 20.0)
    
    def teste_multiplicacao_por_zero(self):
        """Testa a operação de multiplicação por zero"""
        resposta = self.app.get('/api/multiplicar/7/0')
        dados = json.loads(resposta.data)
        
        self.assertEqual(resposta.status_code, 200)
        self.assertEqual(dados['resultado'], 0.0)
    
    def teste_multiplicacao_numeros_decimais(self):
        """Testa a operação de multiplicação com números decimais"""
        resposta = self.app.get('/api/multiplicar/2.5/4')
        dados = json.loads(resposta.data)
        
        self.assertEqual(resposta.status_code, 200)
        self.assertEqual(dados['resultado'], 10.0)
    
    def teste_multiplicacao_numeros_negativos(self):
        """Testa a operação de multiplicação com números negativos"""
        resposta = self.app.get('/api/multiplicar/-3/4')
        dados = json.loads(resposta.data)
        
        self.assertEqual(resposta.status_code, 200)
        self.assertEqual(dados['resultado'], -12.0)
    
    def teste_divisao_numeros_positivos(self):
        """Testa a operação de divisão com números positivos"""
        resposta = self.app.get('/api/dividir/15/3')
        dados = json.loads(resposta.data)
        
        self.assertEqual(resposta.status_code, 200)
        self.assertEqual(dados['operacao'], 'dividir')
        self.assertEqual(dados['a'], 15.0)
        self.assertEqual(dados['b'], 3.0)
        self.assertEqual(dados['resultado'], 5.0)
    
    def teste_divisao_numeros_decimais(self):
        """Testa a operação de divisão com números decimais"""
        resposta = self.app.get('/api/dividir/7.5/2.5')
        dados = json.loads(resposta.data)
        
        self.assertEqual(resposta.status_code, 200)
        self.assertEqual(dados['resultado'], 3.0)
    
    def teste_divisao_resultado_decimal(self):
        """Testa a operação de divisão com resultado decimal"""
        resposta = self.app.get('/api/dividir/10/3')
        dados = json.loads(resposta.data)
        
        self.assertEqual(resposta.status_code, 200)
        self.assertAlmostEqual(dados['resultado'], 3.333333333333333, places=10)
    
    def teste_divisao_por_zero(self):
        """Testa a operação de divisão por zero (deve retornar erro)"""
        resposta = self.app.get('/api/dividir/10/0')
        dados = json.loads(resposta.data)
        
        self.assertEqual(resposta.status_code, 400)
        self.assertIn('erro', dados)
        self.assertEqual(dados['erro'], 'Divisão por zero não é permitida')
    
    def teste_divisao_de_zero(self):
        """Testa a operação de divisão de zero por um número"""
        resposta = self.app.get('/api/dividir/0/5')
        dados = json.loads(resposta.data)
        
        self.assertEqual(resposta.status_code, 200)
        self.assertEqual(dados['resultado'], 0.0)
    
    def teste_estrutura_resposta_json_soma(self):
        """Testa se a estrutura da resposta JSON está correta para soma"""
        resposta = self.app.get('/api/somar/1/2')
        dados = json.loads(resposta.data)
        
        # Verifica se todas as chaves necessárias estão presentes
        self.assertIn('operacao', dados)
        self.assertIn('a', dados)
        self.assertIn('b', dados)
        self.assertIn('resultado', dados)
        
        # Verifica os tipos de dados
        self.assertIsInstance(dados['operacao'], str)
        self.assertIsInstance(dados['a'], float)
        self.assertIsInstance(dados['b'], float)
        self.assertIsInstance(dados['resultado'], float)
    
    def teste_estrutura_resposta_json_subtracao(self):
        """Testa se a estrutura da resposta JSON está correta para subtração"""
        resposta = self.app.get('/api/subtrair/5/2')
        dados = json.loads(resposta.data)
        
        self.assertIn('operacao', dados)
        self.assertIn('a', dados)
        self.assertIn('b', dados)
        self.assertIn('resultado', dados)
        self.assertEqual(dados['operacao'], 'subtrair')
    
    def teste_estrutura_resposta_json_multiplicacao(self):
        """Testa se a estrutura da resposta JSON está correta para multiplicação"""
        resposta = self.app.get('/api/multiplicar/3/4')
        dados = json.loads(resposta.data)
        
        self.assertIn('operacao', dados)
        self.assertIn('a', dados)
        self.assertIn('b', dados)
        self.assertIn('resultado', dados)
        self.assertEqual(dados['operacao'], 'multiplicar')
    
    def teste_estrutura_resposta_json_divisao(self):
        """Testa se a estrutura da resposta JSON está correta para divisão"""
        resposta = self.app.get('/api/dividir/8/2')
        dados = json.loads(resposta.data)
        
        self.assertIn('operacao', dados)
        self.assertIn('a', dados)
        self.assertIn('b', dados)
        self.assertIn('resultado', dados)
        self.assertEqual(dados['operacao'], 'dividir')
    
    def teste_numeros_muito_grandes(self):
        """Testa operações com números muito grandes"""
        resposta = self.app.get('/api/somar/999999999/1')
        dados = json.loads(resposta.data)
        
        self.assertEqual(resposta.status_code, 200)
        self.assertEqual(dados['resultado'], 1000000000.0)
    
    def teste_numeros_muito_pequenos(self):
        """Testa operações com números muito pequenos"""
        resposta = self.app.get('/api/multiplicar/0.0001/0.0001')
        dados = json.loads(resposta.data)
        
        self.assertEqual(resposta.status_code, 200)
        self.assertAlmostEqual(dados['resultado'], 0.00000001, places=8)


class TesteConfiguracao(unittest.TestCase):
    """Classe de teste para configurações da aplicação"""
    
    def setUp(self):
        """Configuração inicial para cada teste"""
        self.app = app.test_client()
        self.app.testing = True
    
    def teste_aplicacao_existe(self):
        """Testa se a aplicação Flask foi criada corretamente"""
        self.assertIsNotNone(app)
        self.assertEqual(app.name, 'app.app')
    
    def teste_endpoint_inexistente(self):
        """Testa comportamento com endpoint que não existe"""
        resposta = self.app.get('/api/inexistente/1/2')
        self.assertEqual(resposta.status_code, 404)
    
    def teste_metodo_post_nao_permitido(self):
        """Testa se métodos POST não são permitidos nos endpoints GET"""
        resposta = self.app.post('/api/somar/1/2')
        self.assertEqual(resposta.status_code, 405)  # Method Not Allowed


if __name__ == '__main__':
    # Configuração para executar os testes com relatório detalhado
    unittest.main(verbosity=2)