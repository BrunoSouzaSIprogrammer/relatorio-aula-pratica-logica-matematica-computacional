"""
Gerador dos diagramas editáveis em formato .drawio (mxGraph XML) e dos espaços
reservados (placeholders) para as capturas de tela do processo de construção.

Arquivos gerados:
- diagramas/etapa1_inicio_variaveis.drawio
- diagramas/etapa2_entrada_processamento.drawio
- diagramas/etapa3_diagrama_completo.drawio
- diagramas/diagrama_de_blocos_completo.drawio (arquivo único com 3 abas)
- capturas/placeholders/etapa1_criacao.png
- capturas/placeholders/etapa2_construcao.png
- capturas/placeholders/etapa3_decisao.png
"""

import os
import xml.etree.ElementTree as ET
from PIL import Image, ImageDraw, ImageFont


STYLE_TERMINATOR_START = (
    "rounded=1;whiteSpace=wrap;html=1;arcSize=50;"
    "fillColor=#d5e8d4;strokeColor=#16a34a;strokeWidth=2;fontStyle=1;fontSize=12;fontColor=#0f172a;"
)
STYLE_TERMINATOR_END = (
    "rounded=1;whiteSpace=wrap;html=1;arcSize=50;"
    "fillColor=#fee2e2;strokeColor=#dc2626;strokeWidth=2;fontStyle=1;fontSize=12;fontColor=#0f172a;"
)
STYLE_PROCESS = (
    "rounded=0;whiteSpace=wrap;html=1;"
    "fillColor=#eff6ff;strokeColor=#2563eb;strokeWidth=2;fontSize=12;fontColor=#0f172a;"
)
STYLE_IO = (
    "shape=parallelogram;perimeter=parallelogramPerimeter;whiteSpace=wrap;html=1;fixedSize=1;size=18;"
    "fillColor=#faf5ff;strokeColor=#9333ea;strokeWidth=2;fontSize=12;fontColor=#0f172a;"
)
STYLE_IO_APROV = (
    "shape=parallelogram;perimeter=parallelogramPerimeter;whiteSpace=wrap;html=1;fixedSize=1;size=18;"
    "fillColor=#ecfdf5;strokeColor=#059669;strokeWidth=2;fontStyle=1;fontSize=12;fontColor=#0f172a;"
)
STYLE_IO_REPR = (
    "shape=parallelogram;perimeter=parallelogramPerimeter;whiteSpace=wrap;html=1;fixedSize=1;size=18;"
    "fillColor=#fff1f2;strokeColor=#e11d48;strokeWidth=2;fontStyle=1;fontSize=12;fontColor=#0f172a;"
)
STYLE_DECISION = (
    "rhombus;whiteSpace=wrap;html=1;"
    "fillColor=#fffbeb;strokeColor=#d97706;strokeWidth=2;fontStyle=1;fontSize=12;fontColor=#0f172a;"
)
STYLE_CONNECTOR = (
    "ellipse;whiteSpace=wrap;html=1;aspect=fixed;"
    "fillColor=#f1f5f9;strokeColor=#475569;strokeWidth=2;"
)
STYLE_EDGE_DEFAULT = (
    "edgeStyle=orthogonalEdgeStyle;rounded=0;orthogonalLoop=1;jettySize=auto;html=1;"
    "strokeColor=#475569;strokeWidth=1.8;endArrow=classic;endFill=1;fontSize=11;fontStyle=1;"
)


def _add_vertex(root, cell_id, value, style, x, y, w, h):
    cell = ET.SubElement(
        root,
        "mxCell",
        {"id": cell_id, "value": value, "style": style, "vertex": "1", "parent": "1"},
    )
    ET.SubElement(
        cell,
        "mxGeometry",
        {"x": str(x), "y": str(y), "width": str(w), "height": str(h), "as": "geometry"},
    )
    return cell


def _add_edge(root, cell_id, source, target, value="", style=STYLE_EDGE_DEFAULT, waypoints=None):
    cell = ET.SubElement(
        root,
        "mxCell",
        {
            "id": cell_id,
            "value": value,
            "style": style,
            "edge": "1",
            "parent": "1",
            "source": source,
            "target": target,
        },
    )
    geom = ET.SubElement(cell, "mxGeometry", {"relative": "1", "as": "geometry"})
    if waypoints:
        arr = ET.SubElement(geom, "Array", {"as": "points"})
        for wx, wy in waypoints:
            ET.SubElement(arr, "mxPoint", {"x": str(wx), "y": str(wy)})
    return cell


def build_diagram_element(diag_id, name, stage):
    diagram = ET.Element("diagram", {"id": diag_id, "name": name})
    model = ET.SubElement(
        diagram,
        "mxGraphModel",
        {
            "dx": "1000",
            "dy": "900",
            "grid": "1",
            "gridSize": "10",
            "guides": "1",
            "tooltips": "1",
            "connect": "1",
            "arrows": "1",
            "fold": "1",
            "page": "1",
            "pageScale": "1",
            "pageWidth": "827",
            "pageHeight": "1169",
            "math": "0",
            "shadow": "0",
        },
    )
    root = ET.SubElement(model, "root")
    ET.SubElement(root, "mxCell", {"id": "0"})
    ET.SubElement(root, "mxCell", {"id": "1", "parent": "0"})

    cx = 410  # Centro da página A4 (827px)

    # Etapa 1: Início, Declaração, Pedir e Ler Prova 1
    _add_vertex(root, "n_inicio", "INÍCIO", STYLE_TERMINATOR_START, cx - 90, 30, 180, 46)
    _add_vertex(
        root,
        "n_decl",
        "<b>Declaração de Variáveis</b><br>nota1, nota2, media : Real",
        STYLE_PROCESS,
        cx - 130,
        100,
        260,
        54,
    )
    _add_vertex(
        root,
        "n_pedir1",
        '<b>Saída:</b><br>"Informe a nota da Prova 1:"',
        STYLE_IO,
        cx - 140,
        178,
        280,
        54,
    )
    _add_vertex(
        root,
        "n_ler1",
        "<b>Entrada:</b><br>Ler nota1",
        STYLE_IO,
        cx - 120,
        256,
        240,
        50,
    )

    _add_edge(root, "e1", "n_inicio", "n_decl")
    _add_edge(root, "e2", "n_decl", "n_pedir1")
    _add_edge(root, "e3", "n_pedir1", "n_ler1")

    if stage >= 2:
        _add_vertex(
            root,
            "n_pedir2",
            '<b>Saída:</b><br>"Informe a nota da Prova 2:"',
            STYLE_IO,
            cx - 140,
            330,
            280,
            54,
        )
        _add_vertex(
            root,
            "n_ler2",
            "<b>Entrada:</b><br>Ler nota2",
            STYLE_IO,
            cx - 120,
            408,
            240,
            50,
        )
        _add_vertex(
            root,
            "n_calc",
            "<b>Cálculo da Média</b><br>media = (nota1 + nota2) / 2",
            STYLE_PROCESS,
            cx - 135,
            482,
            270,
            54,
        )
        _add_vertex(
            root,
            "n_exib_m",
            '<b>Saída:</b><br>"Média Final: ", media',
            STYLE_IO,
            cx - 140,
            560,
            280,
            54,
        )

        _add_edge(root, "e4", "n_ler1", "n_pedir2")
        _add_edge(root, "e5", "n_pedir2", "n_ler2")
        _add_edge(root, "e6", "n_ler2", "n_calc")
        _add_edge(root, "e7", "n_calc", "n_exib_m")

    if stage >= 3:
        _add_vertex(
            root,
            "n_dec",
            "media &gt;= 6.0 ?",
            STYLE_DECISION,
            cx - 110,
            642,
            220,
            96,
        )
        _add_vertex(
            root,
            "n_aprov",
            'Exibir:<br>"Aluno Aprovado!"',
            STYLE_IO_APROV,
            cx - 330,
            770,
            220,
            56,
        )
        _add_vertex(
            root,
            "n_repr",
            'Exibir:<br>"Aluno Reprovado!"',
            STYLE_IO_REPR,
            cx + 110,
            770,
            220,
            56,
        )
        _add_vertex(root, "n_conn", "", STYLE_CONNECTOR, cx - 10, 865, 20, 20)
        _add_vertex(root, "n_fim", "FIM", STYLE_TERMINATOR_END, cx - 90, 915, 180, 46)

        _add_edge(root, "e8", "n_exib_m", "n_dec")
        _add_edge(
            root,
            "e9_sim",
            "n_dec",
            "n_aprov",
            value="SIM (media >= 6)",
            style=(
                "edgeStyle=orthogonalEdgeStyle;rounded=0;orthogonalLoop=1;jettySize=auto;html=1;"
                "strokeColor=#16a34a;strokeWidth=1.8;endArrow=classic;endFill=1;"
                "fontSize=11;fontStyle=1;fontColor=#15803d;exitX=0;exitY=0.5;exitDx=0;exitDy=0;"
                "entryX=0.5;entryY=0;entryDx=0;entryDy=0;"
            ),
            waypoints=[(cx - 220, 690)],
        )
        _add_edge(
            root,
            "e10_nao",
            "n_dec",
            "n_repr",
            value="NÃO (media < 6)",
            style=(
                "edgeStyle=orthogonalEdgeStyle;rounded=0;orthogonalLoop=1;jettySize=auto;html=1;"
                "strokeColor=#dc2626;strokeWidth=1.8;endArrow=classic;endFill=1;"
                "fontSize=11;fontStyle=1;fontColor=#b91c1c;exitX=1;exitY=0.5;exitDx=0;exitDy=0;"
                "entryX=0.5;entryY=0;entryDx=0;entryDy=0;"
            ),
            waypoints=[(cx + 220, 690)],
        )
        _add_edge(
            root,
            "e11",
            "n_aprov",
            "n_conn",
            style=(
                "edgeStyle=orthogonalEdgeStyle;rounded=0;orthogonalLoop=1;jettySize=auto;html=1;"
                "strokeColor=#475569;strokeWidth=1.8;endArrow=none;endFill=0;"
                "exitX=0.5;exitY=1;exitDx=0;exitDy=0;entryX=0;entryY=0.5;entryDx=0;entryDy=0;"
            ),
            waypoints=[(cx - 220, 875)],
        )
        _add_edge(
            root,
            "e12",
            "n_repr",
            "n_conn",
            style=(
                "edgeStyle=orthogonalEdgeStyle;rounded=0;orthogonalLoop=1;jettySize=auto;html=1;"
                "strokeColor=#475569;strokeWidth=1.8;endArrow=none;endFill=0;"
                "exitX=0.5;exitY=1;exitDx=0;exitDy=0;entryX=1;entryY=0.5;entryDx=0;entryDy=0;"
            ),
            waypoints=[(cx + 220, 875)],
        )
        _add_edge(root, "e13", "n_conn", "n_fim")

    return diagram


def write_drawio_file(filepath, pages):
    mxfile = ET.Element(
        "mxfile",
        {
            "host": "app.diagrams.net",
            "modified": "2026-11-27T09:50:00.000Z",
            "agent": "Python",
            "version": "24.0.0",
            "type": "device",
        },
    )
    for diag_id, name, stage in pages:
        mxfile.append(build_diagram_element(diag_id, name, stage))

    ET.indent(mxfile, space="  ")
    tree = ET.ElementTree(mxfile)
    tree.write(filepath, encoding="utf-8", xml_declaration=True)


def _get_font(size, bold=False):
    for p in [
        "C:/Windows/Fonts/arialbd.ttf" if bold else "C:/Windows/Fonts/arial.ttf",
        "C:/Windows/Fonts/calibrib.ttf" if bold else "C:/Windows/Fonts/calibri.ttf",
    ]:
        if os.path.exists(p):
            try:
                return ImageFont.truetype(p, size)
            except Exception:
                pass
    return ImageFont.load_default()


def create_placeholder_png(filepath, titulo, instrucao, nome_arquivo_esperado):
    w, h = 1200, 560
    img = Image.new("RGB", (w, h), (248, 250, 252))
    draw = ImageDraw.Draw(img)

    # Borda tracejada externa
    margin = 24
    dash_len = 16
    gap_len = 10
    color_border = (148, 163, 184)
    for x in range(margin, w - margin, dash_len + gap_len):
        x2 = min(x + dash_len, w - margin)
        draw.line([(x, margin), (x2, margin)], fill=color_border, width=3)
        draw.line([(x, h - margin), (x2, h - margin)], fill=color_border, width=3)
    for y in range(margin, h - margin, dash_len + gap_len):
        y2 = min(y + dash_len, h - margin)
        draw.line([(margin, y), (margin, y2)], fill=color_border, width=3)
        draw.line([(w - margin, y), (w - margin, y2)], fill=color_border, width=3)

    f_badge = _get_font(20, bold=True)
    f_title = _get_font(28, bold=True)
    f_body = _get_font(22, bold=False)
    f_code = _get_font(20, bold=True)

    # Faixa superior informativa
    draw.rounded_rectangle([380, 75, 820, 122], radius=8, fill=(226, 232, 240), outline=(148, 163, 184), width=2)
    b_txt = "ESPAÇO RESERVADO PARA CAPTURA DE TELA"
    bb = draw.textbbox((0, 0), b_txt, font=f_badge)
    draw.text(((w - (bb[2] - bb[0])) // 2, 87), b_txt, font=f_badge, fill=(51, 65, 85))

    # Título da etapa
    tb = draw.textbbox((0, 0), titulo, font=f_title)
    draw.text(((w - (tb[2] - tb[0])) // 2, 165), titulo, font=f_title, fill=(15, 23, 42))

    # Descrição
    ib = draw.textbbox((0, 0), instrucao, font=f_body)
    draw.text(((w - (ib[2] - ib[0])) // 2, 230), instrucao, font=f_body, fill=(71, 85, 105))

    # Instrução prática
    hint1 = f"1) Salve o print em: {nome_arquivo_esperado} e execute python gerar_docx.py"
    hint2 = "2) Ou no Word: clique com o botão direito nesta imagem -> Alterar Imagem"
    h1b = draw.textbbox((0, 0), hint1, font=f_code)
    h2b = draw.textbbox((0, 0), hint2, font=f_code)
    draw.text(((w - (h1b[2] - h1b[0])) // 2, 330), hint1, font=f_code, fill=(30, 58, 138))
    draw.text(((w - (h2b[2] - h2b[0])) // 2, 375), hint2, font=f_code, fill=(30, 58, 138))

    img.save(filepath, dpi=(150, 150))


def main():
    os.makedirs("diagramas", exist_ok=True)
    os.makedirs(os.path.join("capturas", "placeholders"), exist_ok=True)

    write_drawio_file(
        os.path.join("diagramas", "etapa1_inicio_variaveis.drawio"),
        [("etapa1", "1 - Início e Entrada", 1)],
    )
    write_drawio_file(
        os.path.join("diagramas", "etapa2_entrada_processamento.drawio"),
        [("etapa2", "2 - Cálculo da Média", 2)],
    )
    write_drawio_file(
        os.path.join("diagramas", "etapa3_diagrama_completo.drawio"),
        [("etapa3", "3 - Diagrama Completo", 3)],
    )
    write_drawio_file(
        os.path.join("diagramas", "diagrama_de_blocos_completo.drawio"),
        [
            ("etapa1", "1 - Início e Entrada", 1),
            ("etapa2", "2 - Cálculo da Média", 2),
            ("etapa3", "3 - Diagrama Completo", 3),
        ],
    )

    create_placeholder_png(
        os.path.join("capturas", "placeholders", "etapa1_criacao.png"),
        "Captura de Tela 1 — Criação e Blocos Iniciais",
        "Mostre a criação do diagrama, início, declaração de variáveis e leitura da Prova 1.",
        "capturas/etapa1_criacao.png",
    )
    create_placeholder_png(
        os.path.join("capturas", "placeholders", "etapa2_construcao.png"),
        "Captura de Tela 2 — Leitura da Prova 2 e Cálculo da Média",
        "Mostre a inserção dos blocos da Prova 2, cálculo (nota1 + nota2) / 2 e exibição.",
        "capturas/etapa2_construcao.png",
    )
    create_placeholder_png(
        os.path.join("capturas", "placeholders", "etapa3_decisao.png"),
        "Captura de Tela 3 — Decisão Condicional e Finalização",
        "Mostre o losango (média >= 6.0), ramos Aprovado/Reprovado e o bloco FIM.",
        "capturas/etapa3_decisao.png",
    )
    print("Arquivos .drawio e placeholders PNG gerados com sucesso.")


if __name__ == "__main__":
    main()
