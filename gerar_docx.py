"""
Script para geração do Relatório de Aula Prática em formato DOCX a partir do
Modelo de Atividade Textual institucional (ABNT e Sumário Automático).

Aluno: Bruno Cardoso De Oliveira Souza (RA: 8447403702)
Curso: Sistemas da Informação
Disciplina: Lógica e Matemática Computacional
Orientadora: Profª Adriane Aparecida Loper
Local/Data: Uberlândia/MG — 27/11/2026
"""

import copy
import os
from docx import Document
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Inches, Pt


TEMPLATE_PATH = "Modelo de Atividade Textual.docx"
OUTPUT_DOCX = "Relatorio_Aula_Pratica_Logica_Matematica_Computacional.docx"

W_NS = "http://schemas.openxmlformats.org/wordprocessingml/2006/main"


def _set_paragraph_text_preserve_format(p_el, new_text):
    """Atualiza o texto de um elemento <w:p> preservando pPr e rPr, removendo smartTags/runs antigos."""
    first_rpr = p_el.find(f".//{{{W_NS}}}r/{{{W_NS}}}rPr")
    saved_rpr = copy.deepcopy(first_rpr) if first_rpr is not None else None

    for child in list(p_el):
        if child.tag != f"{{{W_NS}}}pPr":
            p_el.remove(child)

    if not new_text:
        return

    r_el = OxmlElement("w:r")
    if saved_rpr is not None:
        r_el.append(saved_rpr)
    t_el = OxmlElement("w:t")
    if new_text.startswith(" ") or new_text.endswith(" "):
        t_el.set(qn("xml:space"), "preserve")
    t_el.text = new_text
    r_el.append(t_el)
    p_el.append(r_el)


def _atualizar_caixas_de_texto_capa_e_folha(doc):
    """Atualiza todas as caixas de texto (Choice e Fallback) da Capa e Folha de Rosto."""
    body = doc.element.body
    for tb in body.iter(f"{{{W_NS}}}txbxContent"):
        ps = tb.findall(f"{{{W_NS}}}p")
        texts = [
            "".join(el.text or "" for el in p.iter(f"{{{W_NS}}}t")).strip()
            for p in ps
        ]
        joined = " | ".join(t for t in texts if t)

        if "NOME DO CURSO" in joined:
            _set_paragraph_text_preserve_format(ps[0], "Sistemas da Informação")

        elif "nome do(s) autor(es)" in joined:
            _set_paragraph_text_preserve_format(ps[0], "Bruno Cardoso De Oliveira Souza")

        elif "título do trabalho" in joined:
            _set_paragraph_text_preserve_format(ps[0], "Relatório de Aula Prática:")
            if len(ps) > 1:
                _set_paragraph_text_preserve_format(
                    ps[1], "Diagrama de Blocos para Cálculo de Média de Dois Valores"
                )

        elif "Trabalho textual apresentado" in joined:
            _set_paragraph_text_preserve_format(
                ps[0],
                "Relatório de aula prática apresentado à disciplina de Lógica e Matemática "
                "Computacional do curso de Sistemas da Informação, como requisito parcial "
                "para a obtenção de média semestral.",
            )
            if len(ps) > 1:
                _set_paragraph_text_preserve_format(
                    ps[1], "Discente: Bruno Cardoso De Oliveira Souza (RA: 8447403702)"
                )
            if len(ps) > 2:
                _set_paragraph_text_preserve_format(
                    ps[2], "Orientadora: Profª Adriane Aparecida Loper"
                )
            for extra_p in ps[3:]:
                _set_paragraph_text_preserve_format(extra_p, "")

        elif texts and texts[0] == "Cidade":
            _set_paragraph_text_preserve_format(ps[0], "Uberlândia/MG")
            if len(ps) > 1:
                _set_paragraph_text_preserve_format(ps[1], "2026")


def _limpar_corpo_apos_sumario(doc):
    """Mantém Capa, Folha de Rosto, Sumário e a quebra de seção pré-textual intactos."""
    body = doc.element.body
    children = list(body)

    sect_idx = None
    for idx, child in enumerate(children):
        if child.tag == f"{{{W_NS}}}p":
            ppr = child.find(f"{{{W_NS}}}pPr")
            if ppr is not None and ppr.find(f"{{{W_NS}}}sectPr") is not None:
                sect_idx = idx
                break

    if sect_idx is None:
        raise RuntimeError(
            "Quebra de seção após o Sumário não encontrada no modelo institucional."
        )

    # Remove tudo entre a quebra de seção do Sumário e o sectPr final do documento
    for child in children[sect_idx + 1 :]:
        if child.tag != f"{{{W_NS}}}sectPr":
            body.remove(child)


def _habilitar_atualizacao_automatica_campos(doc):
    """Garante <w:updateFields w:val='true'/> em settings.xml."""
    settings = doc.settings.element
    if settings.find(f"{{{W_NS}}}updateFields") is None:
        uf = OxmlElement("w:updateFields")
        uf.set(qn("w:val"), "true")
        settings.append(uf)


def _add_paragrafo_abnt(doc, text):
    """Adiciona parágrafo usando o estilo oficial 'Parágrafo' do modelo."""
    p = doc.add_paragraph(text, style="Parágrafo")
    return p


def _resolver_caminho_captura(nome_arquivo):
    """Usa a captura real em capturas/ se existir; caso contrário, usa o placeholder."""
    real_path = os.path.join("capturas", nome_arquivo)
    if os.path.exists(real_path):
        return real_path, False
    placeholder_path = os.path.join("capturas", "placeholders", nome_arquivo)
    if os.path.exists(placeholder_path):
        return placeholder_path, True
    raise FileNotFoundError(
        f"Nenhuma imagem encontrada para '{nome_arquivo}' em capturas/ ou capturas/placeholders/."
    )


def _add_figura_abnt(doc, numero, titulo, caminho_imagem, fonte, largura=Inches(5.6)):
    """Insere figura no padrão ABNT: legenda acima, imagem centralizada e fonte abaixo."""
    p_cap = doc.add_paragraph(style="Título de Figura")
    p_cap.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_cap.paragraph_format.keep_together = True
    p_cap.paragraph_format.keep_with_next = True
    p_cap.paragraph_format.space_before = Pt(10)
    p_cap.paragraph_format.space_after = Pt(4)
    r_num = p_cap.add_run(f"Figura {numero} – ")
    r_num.bold = True
    p_cap.add_run(titulo)

    p_img = doc.add_paragraph()
    p_img.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_img.paragraph_format.keep_with_next = True
    p_img.paragraph_format.space_before = Pt(0)
    p_img.paragraph_format.space_after = Pt(4)
    p_img.add_run().add_picture(caminho_imagem, width=largura)

    p_src = doc.add_paragraph(fonte, style="Fonte")
    p_src.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_src.paragraph_format.space_before = Pt(0)
    p_src.paragraph_format.space_after = Pt(12)


def _add_referencia_abnt(doc, autor_e_inicio, titulo_negrito, complemento):
    """Adiciona referência bibliográfica no estilo 'Referências' (alinhada à esquerda, ABNT)."""
    p = doc.add_paragraph(style="Referências")
    p.alignment = WD_ALIGN_PARAGRAPH.LEFT
    p.paragraph_format.line_spacing = 1.0
    p.paragraph_format.space_after = Pt(12)
    p.add_run(autor_e_inicio)
    r_tit = p.add_run(titulo_negrito)
    r_tit.bold = True
    p.add_run(complemento)
    return p


def criar_relatorio_docx(output_path=OUTPUT_DOCX):
    if not os.path.exists(TEMPLATE_PATH):
        raise FileNotFoundError(f"Modelo institucional não encontrado: {TEMPLATE_PATH}")

    doc = Document(TEMPLATE_PATH)

    # 1. Atualizar Capa e Folha de Rosto preservando estrutura e caixas flutuantes
    _atualizar_caixas_de_texto_capa_e_folha(doc)

    # 2. Preservar Sumário automático e seção pré-textual, removendo textos de instrução do modelo
    _limpar_corpo_apos_sumario(doc)
    _habilitar_atualizacao_automatica_campos(doc)

    # --- 1 INTRODUÇÃO ---
    doc.add_heading("INTRODUÇÃO", level=1)
    _add_paragrafo_abnt(
        doc,
        "A lógica computacional constitui a base para a compreensão e a resolução estruturada de "
        "problemas na área de Sistemas da Informação. Antes da codificação em qualquer linguagem de "
        "programação, é fundamental decompor o problema em uma sequência finita, ordenada e "
        "inequívoca de passos denominada algoritmo (FORBELLONE; EBERSPÄCHER, 2005).",
    )
    _add_paragrafo_abnt(
        doc,
        "Entre as formas de representação algorítmica, o diagrama de blocos (ou fluxograma) "
        "destaca-se por permitir a visualização direta do fluxo de controle, separando de maneira "
        "clara a declaração de variáveis, as operações de entrada e saída de dados, o processamento "
        "aritmético e as decisões condicionais (MANZANO; OLIVEIRA, 2016).",
    )
    _add_paragrafo_abnt(
        doc,
        "Nesse contexto, o objetivo desta aula prática da disciplina de Lógica e Matemática "
        "Computacional é elaborar um diagrama de blocos capaz de solicitar duas notas de prova, "
        "calcular a média aritmética, exibir a média final e informar se o aluno foi aprovado ou "
        "reprovado segundo o critério mínimo igual a seis. Nas seções seguintes, são apresentados "
        "a ferramenta utilizada, o registro das etapas de construção do diagrama e o resultado final "
        "obtido.",
    )

    # --- 2 DESENVOLVIMENTO ---
    doc.add_heading("DESENVOLVIMENTO", level=1)
    _add_paragrafo_abnt(
        doc,
        "O roteiro da aula prática propõe a modelagem de um diagrama de blocos para o cálculo da "
        "média aritmética de duas avaliações escolares, contemplando os dez passos operacionais "
        "descritos a seguir: (1) declarar as variáveis utilizadas; (2) pedir a nota da Prova 1; "
        "(3) realizar a leitura da nota da Prova 1; (4) pedir a nota da Prova 2; (5) realizar a "
        "leitura da nota da Prova 2; (6) calcular a média; (7) exibir a média final; (8) verificar "
        "se a média é maior ou igual a seis (aprovado); (9) verificar se a média é menor que seis "
        "(reprovado); e (10) exibir a situação final do aluno.",
    )

    # --- 2.1 FERRAMENTA EMPREGADA NA CONSTRUÇÃO DO DIAGRAMA ---
    doc.add_heading("Ferramenta empregada na construção do diagrama", level=2)
    _add_paragrafo_abnt(
        doc,
        "Conforme orientado no roteiro de aula prática, a modelagem visual pode ser realizada no "
        "Visual Paradigm Online (opção Block Diagram) ou em outra ferramenta de diagramação "
        "equivalente, como o diagrams.net (draw.io). Para esta atividade, adotou-se a simbologia "
        "padronizada de fluxogramas, garantindo clareza semântica entre os blocos e compatibilidade "
        "com a importação e edição em ambiente web.",
    )
    _add_paragrafo_abnt(
        doc,
        "Cada elemento gráfico foi selecionado conforme sua função lógica: terminadores ovais "
        "para delimitar o início e o fim do algoritmo; retângulos para a declaração das variáveis "
        "reais (nota1, nota2 e media) e o cálculo da média aritmética; paralelogramos para as "
        "mensagens de solicitação, leitura pelo teclado e exibição dos resultados; losango para a "
        "estrutura de decisão condicional; e setas direcionais para indicar a sequência de execução.",
    )

    # --- 2.2 PROCESSO DE CONSTRUÇÃO DO DIAGRAMA DE BLOCOS ---
    doc.add_heading("Processo de construção do diagrama de blocos", level=2)
    _add_paragrafo_abnt(
        doc,
        "A construção do diagrama foi organizada em três etapas incrementais, permitindo validar "
        "a sequência lógica desde a criação do projeto em branco na ferramenta até a ramificação "
        "condicional de aprovação ou reprovação.",
    )

    _add_paragrafo_abnt(
        doc,
        "Na primeira etapa, iniciou-se um novo diagrama em branco na área de trabalho da "
        "ferramenta e inseriu-se o terminador INÍCIO, conectado ao bloco de declaração das "
        "variáveis reais (nota1, nota2, media : Real). Em seguida, adicionaram-se os blocos de "
        "saída para solicitar a nota da Prova 1 e de entrada para armazenar o valor lido em nota1, "
        "conforme ilustrado na Figura 1.",
    )
    img1, _ = _resolver_caminho_captura("etapa1_criacao.png")
    _add_figura_abnt(
        doc,
        1,
        "Criação do diagrama e inserção dos blocos iniciais na ferramenta",
        img1,
        "Fonte: Elaborado pelo autor (2026).",
        largura=Inches(5.6),
    )

    _add_paragrafo_abnt(
        doc,
        "Na segunda etapa, deu-se continuidade ao fluxo sequencial com os blocos responsáveis por "
        "pedir e ler a nota da Prova 2 (nota2). Logo após a captura das duas entradas, incluiu-se "
        "o bloco de processamento para o cálculo da média aritmética, dado pela expressão "
        "media = (nota1 + nota2) / 2, seguido do bloco de saída encarregado de exibir a média "
        "final ao usuário (Figura 2).",
    )
    img2, _ = _resolver_caminho_captura("etapa2_construcao.png")
    _add_figura_abnt(
        doc,
        2,
        "Inserção dos blocos de leitura da segunda prova, cálculo e exibição da média",
        img2,
        "Fonte: Elaborado pelo autor (2026).",
        largura=Inches(5.6),
    )

    _add_paragrafo_abnt(
        doc,
        "Na terceira etapa, modelou-se a tomada de decisão por meio de um losango contendo o "
        "teste relacional media >= 6.0. O ramo verdadeiro (SIM) foi direcionado ao bloco de saída "
        "que exibe \"Aluno Aprovado!\", enquanto o ramo falso (NÃO, correspondente a media < 6) "
        "foi ligado ao bloco que exibe \"Aluno Reprovado!\". Por fim, ambos os caminhos convergem "
        "para um conector circular antes do terminador FIM (Figura 3).",
    )
    img3, _ = _resolver_caminho_captura("etapa3_decisao.png")
    _add_figura_abnt(
        doc,
        3,
        "Modelagem da estrutura de decisão condicional e finalização do fluxo",
        img3,
        "Fonte: Elaborado pelo autor (2026).",
        largura=Inches(5.6),
    )

    # --- 2.3 DIAGRAMA DE BLOCOS FINALIZADO ---
    doc.add_heading("Diagrama de blocos finalizado", level=2)
    _add_paragrafo_abnt(
        doc,
        "Após a revisão do encadeamento das setas e das condições de desvio, obteve-se o diagrama "
        "de blocos completo apresentado na Figura 4. O fluxo atende integralmente aos dez pontos "
        "exigidos no roteiro da prática, assegurando que a leitura das duas notas preceda o cálculo "
        "da média e que o critério de corte igual a 6,0 encaminhe corretamente o resultado para "
        "aprovação ou reprovação.",
    )
    diag_final = os.path.abspath("diagrama_de_blocos.png")
    if not os.path.exists(diag_final):
        raise FileNotFoundError(f"Diagrama final não encontrado: {diag_final}")
    _add_figura_abnt(
        doc,
        4,
        "Diagrama de blocos para o cálculo da média de dois valores e verificação da situação do aluno",
        diag_final,
        "Fonte: Elaborado pelo autor (2026).",
        largura=Inches(4.7),
    )

    # --- 3 CONCLUSÃO ---
    doc.add_heading("CONCLUSÃO", level=1)
    _add_paragrafo_abnt(
        doc,
        "Com o desenvolvimento desta atividade prática, foi possível estruturar e documentar de "
        "forma objetiva o diagrama de blocos destinado ao cálculo da média aritmética de duas "
        "provas e à classificação automática da situação escolar do aluno. Todas as etapas "
        "solicitadas no roteiro — da declaração de variáveis à exibição da aprovação ou reprovação "
        "— foram representadas em sequência lógica coerente.",
    )
    _add_paragrafo_abnt(
        doc,
        "A utilização da ferramenta de modelagem e o registro visual do passo a passo reforçaram "
        "a compreensão dos fundamentos da lógica computacional, evidenciando como a representação "
        "gráfica facilita a verificação do fluxo de entrada, processamento, decisão condicional e "
        "saída antes da etapa de programação.",
    )

    # --- REFERÊNCIAS ---
    doc.add_heading("REFERÊNCIAS", level=6)
    _add_referencia_abnt(
        doc,
        "FORBELLONE, André Luiz Villar; EBERSPÄCHER, Henri Frederico. ",
        "Lógica de programação",
        ": a construção de algoritmos e estruturas de dados. 3. ed. São Paulo: Prentice Hall, 2005.",
    )
    _add_referencia_abnt(
        doc,
        "JGRAPH. ",
        "diagrams.net (draw.io)",
        ": online flowchart maker and diagram software. Disponível em: https://app.diagrams.net/. "
        "Acesso em: 27 nov. 2026.",
    )
    _add_referencia_abnt(
        doc,
        "MANZANO, José Augusto N. G.; OLIVEIRA, Jayr Figueiredo de. ",
        "Algoritmos",
        ": lógica para desenvolvimento de programação de computadores. 28. ed. São Paulo: Érica, 2016.",
    )
    _add_referencia_abnt(
        doc,
        "VISUAL PARADIGM. ",
        "Visual Paradigm Online",
        ": free online diagram software. Disponível em: https://online.visual-paradigm.com/. "
        "Acesso em: 27 nov. 2026.",
    )

    doc.save(output_path)
    print(f"Documento DOCX salvo com sucesso em: {output_path}")


if __name__ == "__main__":
    criar_relatorio_docx()
