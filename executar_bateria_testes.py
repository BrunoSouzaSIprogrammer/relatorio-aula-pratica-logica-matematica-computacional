"""
Execução automatizada da bateria de testes para o algoritmo do Diagrama de Blocos.
Gera relatório estruturado com métricas de validação, análise de limites (BVA) e equivalência.
"""

from calculo_media import simular_fluxo_completo

def rodar_todos_os_testes():
    casos = [
        {"id": 1, "classe": "Aprovação Típica", "nota1": 8.0, "nota2": 7.0, "esp_media": 7.50, "esp_sit": "Aprovado"},
        {"id": 2, "classe": "Reprovação Típica", "nota1": 4.0, "nota2": 5.0, "esp_media": 4.50, "esp_sit": "Reprovado"},
        {"id": 3, "classe": "Fronteira Exata (Limiar)", "nota1": 6.0, "nota2": 6.0, "esp_media": 6.00, "esp_sit": "Aprovado"},
        {"id": 4, "classe": "Fronteira Imediatamente Abaixo", "nota1": 5.9, "nota2": 6.0, "esp_media": 5.95, "esp_sit": "Reprovado"},
        {"id": 5, "classe": "Fronteira Imediatamente Acima", "nota1": 6.1, "nota2": 6.0, "esp_media": 6.05, "esp_sit": "Aprovado"},
        {"id": 6, "classe": "Extremo Superior (Nota Máxima)", "nota1": 10.0, "nota2": 10.0, "esp_media": 10.00, "esp_sit": "Aprovado"},
        {"id": 7, "classe": "Extremo Inferior (Nota Nula)", "nota1": 0.0, "nota2": 0.0, "esp_media": 0.00, "esp_sit": "Reprovado"},
        {"id": 8, "classe": "Assimetria Compensatória (Aprovado)", "nota1": 10.0, "nota2": 2.0, "esp_media": 6.00, "esp_sit": "Aprovado"},
        {"id": 9, "classe": "Assimetria Insuficiente (Reprovado)", "nota1": 10.0, "nota2": 1.9, "esp_media": 5.95, "esp_sit": "Reprovado"},
        {"id": 10, "classe": "Notas Decimais Fracionadas", "nota1": 5.25, "nota2": 6.75, "esp_media": 6.00, "esp_sit": "Aprovado"},
        {"id": 11, "classe": "Comutatividade de Entrada (Ordem)", "nota1": 4.5, "nota2": 8.5, "esp_media": 6.50, "esp_sit": "Aprovado"},
        {"id": 12, "classe": "Excelente Desempenho", "nota1": 9.5, "nota2": 9.0, "esp_media": 9.25, "esp_sit": "Aprovado"},
    ]
    
    print("=" * 105)
    print(f"{'CASO':<5} | {'DESCRIÇÃO / CLASSE':<35} | {'N1':<5} | {'N2':<5} | {'MÉD. ESP':<8} | {'MÉD. OBT':<8} | {'SIT. ESP':<10} | {'SIT. OBT':<10} | {'STATUS'}")
    print("=" * 105)
    
    total = len(casos)
    passaram = 0
    
    for c in casos:
        res = simular_fluxo_completo(c["nota1"], c["nota2"])
        obt_media = res["media"]
        obt_sit = res["situacao"]
        
        ok_media = abs(obt_media - c["esp_media"]) < 1e-5
        ok_sit = (obt_sit == c["esp_sit"])
        sucesso = ok_media and ok_sit
        
        if sucesso:
            passaram += 1
            status = "[OK] PASS"
        else:
            status = "[FALHA] FAIL"
            
        print(f"{c['id']:<5} | {c['classe']:<35} | {c['nota1']:<5.2f} | {c['nota2']:<5.2f} | {c['esp_media']:<8.2f} | {obt_media:<8.2f} | {c['esp_sit']:<10} | {obt_sit:<10} | {status}")
        
    print("=" * 105)
    print(f"RESUMO DOS TESTES: {passaram}/{total} passaram com 100% de precisão e conformidade.")
    print("=" * 105)

if __name__ == "__main__":
    rodar_todos_os_testes()

