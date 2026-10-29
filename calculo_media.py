"""
Módulo de cálculo de média e avaliação do aluno conforme Roteiro de Aula Prática:
Lógica e Matemática Computacional.

Problema Proposto:
• Declarar as variáveis que serão utilizadas;
• Pedir a nota da Prova 1.
• Realizar a leitura da nota da Prova 1.
• Pedir a nota da Prova 2.
• Realizar a leitura da nota da Prova 2.
• Calcular a média.
• Exibir a média Final.
• Se a média for maior ou igual a seis, o aluno foi aprovado.
• Se a média for menor que seis, o aluno foi reprovado.
• Exibir se o aluno foi aprovado ou reprovado.
"""

from typing import Tuple, Dict, Any

def calcular_media_e_situacao(nota1: float, nota2: float) -> Tuple[float, str]:
    """
    Calcula a média aritmética de duas notas e determina a situação do aluno.
    
    Critério do roteiro:
    - Se a média for maior ou igual a seis (>= 6.0): Aprovado
    - Se a média for menor que seis (< 6.0): Reprovado
    """
    media = (nota1 + nota2) / 2.0
    if media >= 6.0:
        situacao = "Aprovado"
    else:
        situacao = "Reprovado"
    return media, situacao

def simular_fluxo_completo(nota1: float, nota2: float) -> Dict[str, Any]:
    """
    Simula exatamente o fluxo de execução descrito no diagrama de blocos.
    """
    # 1. Declaração de variáveis (nota1, nota2, media, situacao)
    # 2. Entrada: Nota 1
    # 3. Entrada: Nota 2
    # 4. Processamento: média
    media = (nota1 + nota2) / 2.0
    
    # 5. Decisão: media >= 6.0
    if media >= 6.0:
        situacao = "Aprovado"
    else:
        situacao = "Reprovado"
        
    return {
        "nota1": float(nota1),
        "nota2": float(nota2),
        "media": round(media, 4),
        "media_exibida": f"{media:.2f}",
        "situacao": situacao,
        "aprovado": (situacao == "Aprovado")
    }

if __name__ == "__main__":
    print("--- Teste Manual Interativo ---")
    n1 = 7.5
    n2 = 5.5
    res = simular_fluxo_completo(n1, n2)
    print(f"Nota 1: {res['nota1']}")
    print(f"Nota 2: {res['nota2']}")
    print(f"Média: {res['media_exibida']}")
    print(f"Resultado: {res['situacao']}")

