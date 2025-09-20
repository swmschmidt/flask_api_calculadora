"""
Testes adicionais para casos extremos e configurações da API Calculadora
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


class TesteCasosExtremos(unittest.TestCase):
    """Testes para casos extremos e cenários especiais"""
    
    def setUp(self):
        """Configuração inicial para cada teste"""
        self.app = app.test_client()
        self.app.testing = True
    
    def teste_parametros_com_espacos_url_encoded(self):
        """Testa parâmetros que podem conter caracteres especiais"""
        # Teste com números que contêm ponto decimal
        resposta = self.app.get('/api/somar/1.5/2.5')
        self.assertEqual(resposta.status_code, 200)
        dados = json.loads(resposta.data)
        self.assertEqual(dados['resultado'], 4.0)
    
    def teste_numeros_cientificos_pequenos(self):
        """Testa operações com números em notação científica muito pequenos"""
        resposta = self.app.get('/api/somar/1e-10/2e-10')
        dados = json.loads(resposta.data)
        
        self.assertEqual(resposta.status_code, 200)
        self.assertAlmostEqual(dados['resultado'], 3e-10, places=15)
    
    def teste_numeros_cientificos_grandes(self):
        """Testa operações com números em notação científica muito grandes"""
        resposta = self.app.get('/api/multiplicar/1e10/2e5')
        dados = json.loads(resposta.data)
        
        self.assertEqual(resposta.status_code, 200)
        self.assertEqual(dados['resultado'], 2e15)
    
    def teste_operacoes_com_pi_aproximado(self):
        """Testa operações com aproximação de PI"""
        pi_aproximado = 3.14159
        resposta = self.app.get(f'/api/multiplicar/{pi_aproximado}/2')
        dados = json.loads(resposta.data)
        
        self.assertEqual(resposta.status_code, 200)
        self.assertAlmostEqual(dados['resultado'], 6.28318, places=5)
    
    def teste_operacoes_sequenciais_consistencia(self):
        """Testa se operações sequenciais mantêm consistência"""
        # Teste: (10 + 5) - 5 = 10
        resposta1 = self.app.get('/api/somar/10/5')
        resultado1 = json.loads(resposta1.data)['resultado']
        
        resposta2 = self.app.get(f'/api/subtrair/{resultado1}/5')
        resultado2 = json.loads(resposta2.data)['resultado']
        
        self.assertEqual(resultado2, 10.0)
    
    def teste_divisao_resultado_infinito_pequeno(self):
        """Testa divisão que resulta em número muito pequeno"""
        resposta = self.app.get('/api/dividir/1/1000000')
        dados = json.loads(resposta.data)
        
        self.assertEqual(resposta.status_code, 200)
        self.assertEqual(dados['resultado'], 0.000001)
    
    def teste_multiplicacao_resultado_infinito_grande(self):
        """Testa multiplicação que pode resultar em número muito grande"""
        resposta = self.app.get('/api/multiplicar/1000000/1000000')
        dados = json.loads(resposta.data)
        
        self.assertEqual(resposta.status_code, 200)
        self.assertEqual(dados['resultado'], 1e12)


class TesteValidacaoEntradas(unittest.TestCase):
    """Testes para validação de entradas inválidas"""
    
    def setUp(self):
        """Configuração inicial para cada teste"""
        self.app = app.test_client()
        self.app.testing = True
    
    def teste_entrada_numero_negativo_url(self):
        """Testa entrada de números negativos via URL"""
        # Números negativos em URLs podem ser complicados, testamos com %2D (encoded -)
        resposta = self.app.get('/api/somar/-5/3')
        dados = json.loads(resposta.data)
        
        self.assertEqual(resposta.status_code, 200)
        self.assertEqual(dados['a'], -5.0)
        self.assertEqual(dados['b'], 3.0)
        self.assertEqual(dados['resultado'], -2.0)
    
    def teste_precisao_decimal_alta(self):
        """Testa operações com alta precisão decimal"""
        resposta = self.app.get('/api/dividir/1/3')
        dados = json.loads(resposta.data)
        
        self.assertEqual(resposta.status_code, 200)
        # Verifica se o resultado tem precisão suficiente
        self.assertTrue(dados['resultado'] > 0.33 and dados['resultado'] < 0.34)
    
    def teste_operacao_com_zero_positivo_negativo(self):
        """Testa diferença entre +0 e -0 (se aplicável)"""
        resposta1 = self.app.get('/api/somar/0/0')
        resposta2 = self.app.get('/api/multiplicar/0/5')
        
        dados1 = json.loads(resposta1.data)
        dados2 = json.loads(resposta2.data)
        
        self.assertEqual(dados1['resultado'], 0.0)
        self.assertEqual(dados2['resultado'], 0.0)


class TestePerformanceBasica(unittest.TestCase):
    """Testes básicos de performance e carga"""
    
    def setUp(self):
        """Configuração inicial para cada teste"""
        self.app = app.test_client()
        self.app.testing = True
    
    def teste_multiplas_requisicoes_sequenciais(self):
        """Testa múltiplas requisições sequenciais para verificar estabilidade"""
        resultados = []
        
        for i in range(10):
            resposta = self.app.get(f'/api/somar/{i}/1')
            dados = json.loads(resposta.data)
            resultados.append(dados['resultado'])
            self.assertEqual(resposta.status_code, 200)
        
        # Verifica se todos os resultados estão corretos
        for i, resultado in enumerate(resultados):
            self.assertEqual(resultado, float(i + 1))
    
    def teste_operacoes_diferentes_mesmo_request(self):
        """Testa se diferentes operações funcionam de forma independente"""
        operacoes = [
            ('somar', 5, 3, 8),
            ('subtrair', 10, 4, 6),
            ('multiplicar', 3, 7, 21),
            ('dividir', 15, 3, 5)
        ]
        
        for operacao, a, b, esperado in operacoes:
            resposta = self.app.get(f'/api/{operacao}/{a}/{b}')
            dados = json.loads(resposta.data)
            
            self.assertEqual(resposta.status_code, 200)
            self.assertEqual(dados['resultado'], esperado)
            self.assertEqual(dados['operacao'], operacao)


class TesteHeaders(unittest.TestCase):
    """Testes para verificar headers das respostas HTTP"""
    
    def setUp(self):
        """Configuração inicial para cada teste"""
        self.app = app.test_client()
        self.app.testing = True
    
    def teste_content_type_json(self):
        """Testa se o Content-Type está correto para respostas JSON"""
        resposta = self.app.get('/api/somar/1/2')
        
        self.assertEqual(resposta.status_code, 200)
        self.assertIn('application/json', resposta.content_type)
    
    def teste_resposta_json_valida(self):
        """Testa se a resposta é um JSON válido"""
        resposta = self.app.get('/api/multiplicar/4/5')
        
        # Se conseguir fazer o parse JSON sem erro, está válido
        try:
            dados = json.loads(resposta.data)
            self.assertIsInstance(dados, dict)
        except json.JSONDecodeError:
            self.fail("Resposta não é um JSON válido")


if __name__ == '__main__':
    # Executa os testes com relatório detalhado
    unittest.main(verbosity=2)