"""
Conjunto abrangente de testes unitários para validação do algoritmo do Diagrama de Blocos.
Cobre todas as classes de equivalência, valores de fronteira (Boundary Value Analysis),
cenários de aprovação e reprovação, notas extremas e valores decimais.
"""

import unittest
from calculo_media import calcular_media_e_situacao, simular_fluxo_completo

class TestCalculoMedia(unittest.TestCase):
    
    def test_caso_aprovacao_padrao(self):
        """Caso 1: Notas típicas com aprovação folgada."""
        media, situacao = calcular_media_e_situacao(8.0, 7.0)
        self.assertAlmostEqual(media, 7.5)
        self.assertEqual(situacao, "Aprovado")

    def test_caso_reprovacao_padrao(self):
        """Caso 2: Notas típicas com reprovação clara."""
        media, situacao = calcular_media_e_situacao(4.0, 5.0)
        self.assertAlmostEqual(media, 4.5)
        self.assertEqual(situacao, "Reprovado")

    def test_fronteira_exata_seis(self):
        """Caso 3: Média exatamente 6.0 (limiar crítico de aprovação)."""
        media, situacao = calcular_media_e_situacao(6.0, 6.0)
        self.assertAlmostEqual(media, 6.0)
        self.assertEqual(situacao, "Aprovado", "Média 6.0 deve ser aprovado conforme 'maior ou igual a seis'")

    def test_fronteira_imediatamente_abaixo(self):
        """Caso 4: Média ligeiramente abaixo de 6.0 (ex: 5.95)."""
        media, situacao = calcular_media_e_situacao(5.9, 6.0)
        self.assertAlmostEqual(media, 5.95)
        self.assertEqual(situacao, "Reprovado", "Média 5.95 deve ser reprovado (< 6.0)")

    def test_fronteira_imediatamente_acima(self):
        """Caso 5: Média ligeiramente acima de 6.0 (ex: 6.05)."""
        media, situacao = calcular_media_e_situacao(6.1, 6.0)
        self.assertAlmostEqual(media, 6.05)
        self.assertEqual(situacao, "Aprovado", "Média 6.05 deve ser aprovado (>= 6.0)")

    def test_nota_maxima(self):
        """Caso 6: Ambas as notas máximas (10.0 e 10.0)."""
        media, situacao = calcular_media_e_situacao(10.0, 10.0)
        self.assertAlmostEqual(media, 10.0)
        self.assertEqual(situacao, "Aprovado")

    def test_nota_minima(self):
        """Caso 7: Ambas as notas nulas (0.0 e 0.0)."""
        media, situacao = calcular_media_e_situacao(0.0, 0.0)
        self.assertAlmostEqual(media, 0.0)
        self.assertEqual(situacao, "Reprovado")

    def test_compensacao_notas_assimetricas_aprovado(self):
        """Caso 8: Uma nota máxima e uma nota baixa compensando para média 6.0."""
        media, situacao = calcular_media_e_situacao(10.0, 2.0)
        self.assertAlmostEqual(media, 6.0)
        self.assertEqual(situacao, "Aprovado")

    def test_compensacao_notas_assimetricas_reprovado(self):
        """Caso 9: Uma nota máxima e uma nota insuficiente para atingir 6.0."""
        media, situacao = calcular_media_e_situacao(10.0, 1.9)
        self.assertAlmostEqual(media, 5.95)
        self.assertEqual(situacao, "Reprovado")

    def test_valores_fracionados_reais(self):
        """Caso 10: Valores fracionados variados somando média 6.0."""
        media, situacao = calcular_media_e_situacao(5.25, 6.75)
        self.assertAlmostEqual(media, 6.0)
        self.assertEqual(situacao, "Aprovado")

    def test_ordem_das_notas_comutativa(self):
        """Caso 11: A ordem de entrada da Prova 1 e Prova 2 não altera o resultado da média."""
        m1, s1 = calcular_media_e_situacao(8.5, 4.5)
        m2, s2 = calcular_media_e_situacao(4.5, 8.5)
        self.assertEqual(m1, m2)
        self.assertEqual(s1, s2)
        self.assertEqual(m1, 6.5)
        self.assertEqual(s1, "Aprovado")

    def test_simulacao_fluxo_estrutura_saida(self):
        """Caso 12: Validação da integridade de todos os campos de saída da simulação."""
        res = simular_fluxo_completo(7.0, 9.0)
        self.assertIn("nota1", res)
        self.assertIn("nota2", res)
        self.assertIn("media", res)
        self.assertIn("media_exibida", res)
        self.assertIn("situacao", res)
        self.assertIn("aprovado", res)
        self.assertEqual(res["media"], 8.0)
        self.assertEqual(res["situacao"], "Aprovado")
        self.assertTrue(res["aprovado"])

if __name__ == "__main__":
    unittest.main(verbosity=2)

