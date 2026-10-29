# Diagrama de Blocos — Cálculo de Média e Avaliação de Desempenho Escolar

<div align="center">

![Python](https://img.shields.io/badge/Python-3.14-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Status](https://img.shields.io/badge/Status-✔%20Completo-22c55e?style=for-the-badge)
![Testes](https://img.shields.io/badge/Testes-12%2F12%20PASS-22c55e?style=for-the-badge&logo=checkmarx&logoColor=white)
![Disciplina](https://img.shields.io/badge/Disciplina-Lógica%20e%20Matemática%20Computacional-1E3A8A?style=for-the-badge)
![Licença](https://img.shields.io/badge/Licença-MIT-94a3b8?style=for-the-badge)

**Relatório de Aula Prática — Lógica e Matemática Computacional**

Modelagem de algoritmo em Diagrama de Blocos, implementação em Python e validação por bateria exaustiva de testes automatizados.

</div>

---

## 📋 Sobre o Projeto

Este repositório contém o trabalho prático da disciplina **Lógica e Matemática Computacional**, contemplando:

- **Diagrama de Blocos** completo em alta resolução (300 DPI, norma ISO 5807 / ANSI)
- **Pseudocódigo** estruturado em Portugol/Visualg
- **Implementação em Python 3** do algoritmo de cálculo de média e decisão condicional
- **Relatório Acadêmico** em PDF e DOCX (formatação ABNT)
- **Suíte de Testes Automatizados** com 12 casos de teste (unittest) — 100% de aprovação

**Aluno:** Bruno Cardoso De Oliveira Souza  
**RA:** 8447403702

---

## 🧩 Problema Proposto

Desenvolver um Diagrama de Blocos que:

1. Declara as variáveis que serão utilizadas (`nota1`, `nota2`, `media`)
2. Pede a nota da Prova 1
3. Realiza a leitura da nota da Prova 1
4. Pede a nota da Prova 2
5. Realiza a leitura da nota da Prova 2
6. Calcula a média: `media = (nota1 + nota2) / 2`
7. Exibe a média final
8. Se a média for **≥ 6,0** → Aluno **Aprovado**
9. Se a média for **< 6,0** → Aluno **Reprovado**
10. Exibe a situação final do aluno

---

## 🔷 Diagrama de Blocos

<div align="center">

![Diagrama de Blocos](diagrama_de_blocos.png)

*Figura 1 – Diagrama de Blocos para Cálculo de Média e Tomada de Decisão de Aprovação.*  
*Elaborado conforme a norma internacional ISO/IEC 5807 e ANSI.*

</div>

### Legenda dos Blocos (ISO 5807 / ANSI)

| Forma Geométrica | Significado | Uso no Algoritmo |
|:---:|:---|:---|
| **Oval / Cápsula** | Terminador | `INÍCIO` e `FIM` do fluxo |
| **Retângulo** | Processamento | Declaração de variáveis e cálculo da média |
| **Paralelogramo** | Entrada de Dados | Leitura de `nota1` e `nota2` via teclado |
| **Paralelogramo** | Saída de Dados | Exibição de prompts e resultado final |
| **Losango** | Decisão Condicional | Avaliação de `media >= 6.0` (SIM/NÃO) |

---

## 💻 Pseudocódigo — Portugol

```
Algoritmo "CalculoMediaAprovacao"
// Aluno: Bruno Cardoso De Oliveira Souza | RA: 8447403702
Var
    nota1, nota2, media : real

Inicio
    escreva("Informe a nota da Prova 1: ")
    leia(nota1)

    escreva("Informe a nota da Prova 2: ")
    leia(nota2)

    media <- (nota1 + nota2) / 2
    escreval("Média Final: ", media:4:2)

    se (media >= 6.0) entao
        escreval("Situação: Aluno APROVADO!")
    senao
        escreval("Situação: Aluno REPROVADO!")
    fimse
Fimalgoritmo
```

---

## 🐍 Implementação em Python

O módulo [`calculo_media.py`](calculo_media.py) implementa fielmente o algoritmo:

```python
from calculo_media import simular_fluxo_completo

resultado = simular_fluxo_completo(nota1=8.0, nota2=7.5)

print(f"Nota 1:    {resultado['nota1']}")
print(f"Nota 2:    {resultado['nota2']}")
print(f"Média:     {resultado['media_exibida']}")
print(f"Situação:  {resultado['situacao']}")
```

**Saída:**
```
Nota 1:    8.0
Nota 2:    7.5
Média:     7.75
Situação:  Aprovado
```

---

## 🧪 Bateria de Testes Automatizados

Foram aplicadas as técnicas de **Particionamento em Classes de Equivalência** e **Análise do Valor Limite (BVA)**, cobrindo todos os cenários críticos do algoritmo.

### Executar os testes

```bash
# Suíte completa de testes unitários (unittest)
python -m unittest test_calculo_media.py -v

# Relatório visual da bateria de testes
python executar_bateria_testes.py
```

### Resultados (12/12 aprovados ✅)

| ID | Classe de Teste | Nota 1 | Nota 2 | Média | Situação | Status |
|:---:|:---|:---:|:---:|:---:|:---:|:---:|
| 1 | Aprovação Típica | 8.00 | 7.00 | 7.50 | Aprovado | ✅ PASS |
| 2 | Reprovação Típica | 4.00 | 5.00 | 4.50 | Reprovado | ✅ PASS |
| 3 | **Fronteira Exata (Limiar 6.0)** | 6.00 | 6.00 | **6.00** | Aprovado | ✅ PASS |
| 4 | **Fronteira Imediatamente Abaixo** | 5.90 | 6.00 | **5.95** | Reprovado | ✅ PASS |
| 5 | **Fronteira Imediatamente Acima** | 6.10 | 6.00 | **6.05** | Aprovado | ✅ PASS |
| 6 | Extremo Superior (Nota Máxima) | 10.00 | 10.00 | 10.00 | Aprovado | ✅ PASS |
| 7 | Extremo Inferior (Nota Nula) | 0.00 | 0.00 | 0.00 | Reprovado | ✅ PASS |
| 8 | Assimetria Compensatória | 10.00 | 2.00 | 6.00 | Aprovado | ✅ PASS |
| 9 | Assimetria Insuficiente | 10.00 | 1.90 | 5.95 | Reprovado | ✅ PASS |
| 10 | Notas Decimais Fracionadas | 5.25 | 6.75 | 6.00 | Aprovado | ✅ PASS |
| 11 | Comutatividade de Ordem | 4.50 | 8.50 | 6.50 | Aprovado | ✅ PASS |
| 12 | Desempenho de Excelência | 9.50 | 9.00 | 9.25 | Aprovado | ✅ PASS |

> **Destaque BVA:** O limiar crítico `6.00` foi validado com precisão nos casos 3, 4 e 5, comprovando a correta aplicação do operador `>=` sem desvios por arredondamento.

---

## 📂 Estrutura do Repositório

```
📁 diagrama-blocos-calculo-media/
│
├── 📄 README.md                                          ← Este arquivo
├── 📄 .gitignore                                         ← Arquivos ignorados pelo Git
│
├── 🐍 calculo_media.py                                   ← Módulo principal com o algoritmo
├── 🧪 test_calculo_media.py                              ← Suíte de 12 testes unitários (unittest)
├── 📊 executar_bateria_testes.py                         ← Relatório visual dos testes
│
├── 🎨 gerar_diagrama.py                                  ← Gerador do Diagrama de Blocos (Pillow)
├── 📑 gerar_pdf.py                                       ← Gerador do Relatório em PDF (ReportLab)
├── 📝 gerar_docx.py                                      ← Gerador do Relatório em DOCX (python-docx)
│
├── 🖼️ diagrama_de_blocos.png                            ← Diagrama de Blocos (300 DPI, ISO 5807)
├── 📄 Relatorio_Aula_Pratica_..._Computacional.pdf       ← Relatório Acadêmico (PDF, formato ABNT)
└── 📝 Relatorio_Aula_Pratica_..._Computacional.docx      ← Relatório Acadêmico (DOCX, editável)
```

---

## 🚀 Como Reproduzir

### Pré-requisitos

- Python 3.10+
- Instalar as dependências:

```bash
pip install Pillow reportlab python-docx
```

### Execução Completa

```bash
# 1. Gerar o Diagrama de Blocos em alta resolução (diagrama_de_blocos.png)
python gerar_diagrama.py

# 2. Executar a suíte de testes automatizados
python -m unittest test_calculo_media.py -v

# 3. Visualizar o relatório da bateria de testes
python executar_bateria_testes.py

# 4. Gerar o Relatório Acadêmico em PDF
python gerar_pdf.py

# 5. Gerar o Relatório Acadêmico em DOCX
python gerar_docx.py
```

---

## 📚 Referências

- ASCENCIO, A. F. G.; CAMPOS, E. A. V. **Fundamentos da Programação de Computadores.** 3. ed. São Paulo: Pearson, 2012.
- FORBELLONE, A. L. V.; EBERSPÄCHER, H. F. **Lógica de Programação.** 3. ed. São Paulo: Prentice Hall, 2005.
- ISO/IEC 5807:1985. **Documentation symbols and conventions for data, program and system flowcharts.** Geneva: ISO, 1985.
- MANZANO, J. A. N. G.; OLIVEIRA, J. F. **Algoritmos: Lógica para Desenvolvimento de Programação.** 28. ed. São Paulo: Érica, 2016.

---

## 🪪 Informações Acadêmicas

| Campo | Valor |
|:---|:---|
| **Aluno** | Bruno Cardoso De Oliveira Souza |
| **RA** | 8447403702 |
| **Disciplina** | Lógica e Matemática Computacional |
| **Atividade** | Aula Prática — Diagrama de Blocos |
| **Ano** | 2026 |

---

<div align="center">

Desenvolvido por **Bruno Cardoso De Oliveira Souza** · RA 8447403702

</div>
