# Diagrama de Blocos — Cálculo de Média e Avaliação de Desempenho Escolar

**Relatório de Aula Prática — Lógica e Matemática Computacional**

Repositório com o relatório acadêmico adequado ao **Modelo de Atividade Textual** institucional (normas ABNT e sumário automático), o diagrama de blocos finalizado e os diagramas editáveis por etapa para captura de tela.

## Informações Acadêmicas

| Campo | Valor |
|:---|:---|
| **Aluno** | Bruno Cardoso De Oliveira Souza |
| **RA** | 8447403702 |
| **Curso** | Sistemas da Informação |
| **Disciplina** | Lógica e Matemática Computacional |
| **Orientadora** | Profª Adriane Aparecida Loper |
| **Local / Data** | Uberlândia/MG — 27/11/2026 |

---

## Problema Proposto

Desenvolver um diagrama de blocos para o cálculo da média de dois valores atendendo aos seguintes pontos do roteiro:

1. Declarar as variáveis que serão utilizadas (`nota1`, `nota2`, `media`)
2. Pedir a nota da Prova 1
3. Realizar a leitura da nota da Prova 1
4. Pedir a nota da Prova 2
5. Realizar a leitura da nota da Prova 2
6. Calcular a média: `media = (nota1 + nota2) / 2`
7. Exibir a média final
8. Verificar se a média é maior ou igual a seis (`Aprovado`)
9. Verificar se a média é menor que seis (`Reprovado`)
10. Exibir a situação final do aluno

---

## Diagrama de Blocos Finalizado

![Diagrama de Blocos](diagrama_de_blocos.png)

*Figura – Diagrama de blocos para o cálculo da média de dois valores e verificação da situação do aluno.*

---

## Como Inserir as Capturas de Tela do Processo de Construção

Os diagramas prontos por etapa estão em [`diagramas/`](diagramas/):

- [`diagramas/diagrama_de_blocos_completo.drawio`](diagramas/diagrama_de_blocos_completo.drawio) — arquivo único com 3 abas (`1 - Início e Entrada`, `2 - Cálculo da Média`, `3 - Diagrama Completo`)
- [`diagramas/etapa1_inicio_variaveis.drawio`](diagramas/etapa1_inicio_variaveis.drawio)
- [`diagramas/etapa2_entrada_processamento.drawio`](diagramas/etapa2_entrada_processamento.drawio)
- [`diagramas/etapa3_diagrama_completo.drawio`](diagramas/etapa3_diagrama_completo.drawio)

Para gerar os prints e atualizar o documento final:

1. Abra [`diagramas/diagrama_de_blocos_completo.drawio`](diagramas/diagrama_de_blocos_completo.drawio) no **Visual Paradigm Online** (`https://online.visual-paradigm.com/` → *File → Import From → Draw.io*) ou no **diagrams.net / draw.io** (`https://app.diagrams.net/`).
2. Salve as capturas de tela da ferramenta na pasta [`capturas/`](capturas/) com os nomes:
   - `capturas/etapa1_criacao.png`
   - `capturas/etapa2_construcao.png`
   - `capturas/etapa3_decisao.png`
3. Execute os scripts para atualizar o DOCX, o sumário automático e o PDF:

```bash
python gerar_docx.py
python atualizar_sumario_e_pdf.py
```

Consulte também as instruções detalhadas em [`capturas/README.md`](capturas/README.md).

---

## Estrutura do Projeto

- `Relatorio_Aula_Pratica_Logica_Matematica_Computacional.docx` — Relatório formatado no modelo institucional (ABNT + sumário automático)
- `Relatorio_Aula_Pratica_Logica_Matematica_Computacional.pdf` — Exportação em PDF do relatório
- `Modelo de Atividade Textual.docx` — Modelo institucional de referência
- `diagrama_de_blocos.png` — Diagrama de blocos finalizado em alta resolução
- `diagramas/` — Arquivos `.drawio` editáveis divididos por etapa de construção
- `capturas/` — Pasta para as capturas de tela da ferramenta (com placeholders em `capturas/placeholders/`)
- `gerar_diagrama.py` — Gera `diagrama_de_blocos.png`
- `gerar_drawio.py` — Gera os arquivos `.drawio` e placeholders em `capturas/placeholders/`
- `gerar_docx.py` — Monta o relatório `.docx` a partir de `Modelo de Atividade Textual.docx`
- `atualizar_sumario_e_pdf.py` — Atualiza o sumário automático via Microsoft Word e exporta o `.pdf`
- `calculo_media.py`, `test_calculo_media.py`, `executar_bateria_testes.py` — Implementação auxiliar e testes em Python

---

## Referências

- FORBELLONE, André Luiz Villar; EBERSPÄCHER, Henri Frederico. **Lógica de programação**: a construção de algoritmos e estruturas de dados. 3. ed. São Paulo: Prentice Hall, 2005.
- JGRAPH. **diagrams.net (draw.io)**: online flowchart maker and diagram software. Disponível em: https://app.diagrams.net/. Acesso em: 27 nov. 2026.
- MANZANO, José Augusto N. G.; OLIVEIRA, Jayr Figueiredo de. **Algoritmos**: lógica para desenvolvimento de programação de computadores. 28. ed. São Paulo: Érica, 2016.
- VISUAL PARADIGM. **Visual Paradigm Online**: free online diagram software. Disponível em: https://online.visual-paradigm.com/. Acesso em: 27 nov. 2026.
