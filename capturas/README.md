# Capturas de Tela do Processo de Construção

Os diagramas prontos por etapa já estão disponíveis na pasta [`../diagramas/`](../diagramas/) para você abrir na ferramenta e tirar os prints do processo de construção.

## Passo a passo rápido

1. Acesse o **Visual Paradigm Online** (`https://online.visual-paradigm.com/` → *File → Import From → Draw.io*) ou o **diagrams.net / draw.io** (`https://app.diagrams.net/`).
2. Abra o arquivo [`../diagramas/diagrama_de_blocos_completo.drawio`](../diagramas/diagrama_de_blocos_completo.drawio) (ele já possui 3 abas correspondentes às etapas) ou abra os arquivos individuais:
   - `etapa1_inicio_variaveis.drawio`
   - `etapa2_entrada_processamento.drawio`
   - `etapa3_diagrama_completo.drawio`
3. Faça uma captura de tela (pegando a barra de ferramentas/interface da ferramenta junto ao diagrama em construção) para cada etapa e salve exatamente com estes nomes nesta pasta (`capturas/`):
   - `capturas/etapa1_criacao.png` — Etapa 1: criação do diagrama, `INÍCIO`, declaração de variáveis e leitura da Prova 1.
   - `capturas/etapa2_construcao.png` — Etapa 2: leitura da Prova 2, cálculo da média `(nota1 + nota2) / 2` e exibição da média final.
   - `capturas/etapa3_decisao.png` — Etapa 3: decisão condicional (`media >= 6.0`), ramos de Aprovado/Reprovado e bloco `FIM`.
4. Atualize o relatório e o sumário automático executando:

```bash
python gerar_docx.py
python atualizar_sumario_e_pdf.py
```

> **Alternativa:** você também pode abrir diretamente `Relatorio_Aula_Pratica_Logica_Matematica_Computacional.docx` no Microsoft Word, clicar com o botão direito em cada imagem de espaço reservado → **Alterar Imagem**, atualizar o sumário (`Referências → Atualizar Sumário → Atualizar o índice inteiro`) e salvar.
