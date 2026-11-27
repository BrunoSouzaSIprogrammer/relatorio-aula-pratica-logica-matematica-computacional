"""
Script para geração do Diagrama de Blocos em alta resolução (300 DPI / 2x Supersampling)
utilizando a biblioteca Pillow (PIL).

Segue rigorosamente as normas ISO 5807 / ANSI e os 10 passos do Roteiro de Aula Prática:
1. Declarar variáveis (nota1, nota2, media : Real)
2. Pedir a nota da Prova 1
3. Realizar a leitura da nota da Prova 1
4. Pedir a nota da Prova 2
5. Realizar a leitura da nota da Prova 2
6. Calcular a média: media = (nota1 + nota2) / 2
7. Exibir a média Final
8. Decisão: media >= 6.0 ?
9. Exibir Aluno Aprovado (se media >= 6)
10. Exibir Aluno Reprovado (se media < 6)
"""

import os
from PIL import Image, ImageDraw, ImageFont

def get_font(size: int, bold: bool = False):
    font_paths = [
        "C:/Windows/Fonts/calibrib.ttf" if bold else "C:/Windows/Fonts/calibri.ttf",
        "C:/Windows/Fonts/arialbd.ttf" if bold else "C:/Windows/Fonts/arial.ttf",
        "C:/Windows/Fonts/segoeuib.ttf" if bold else "C:/Windows/Fonts/segoeui.ttf",
    ]
    for p in font_paths:
        if os.path.exists(p):
            try:
                return ImageFont.truetype(p, size)
            except Exception:
                pass
    return ImageFont.load_default()

def draw_flowchart(output_path="diagrama_de_blocos.png"):
    # Resolução ampla para supersampling (2x scale para máxima nitidez)
    SCALE = 2
    W = 1200 * SCALE
    H = 1950 * SCALE
    
    img = Image.new("RGBA", (W, H), (255, 255, 255, 255))
    draw = ImageDraw.Draw(img)
    
    # Paleta de cores corporativa e moderna
    COLOR_BG = (248, 250, 252, 255) # Slate 50
    draw.rectangle([0, 0, W, H], fill=COLOR_BG)
    
    # Fontes
    font_title = get_font(26 * SCALE, bold=True)
    font_sub = get_font(15 * SCALE, bold=False)
    font_block_title = get_font(16 * SCALE, bold=True)
    font_block_text = get_font(14 * SCALE, bold=False)
    font_label = get_font(15 * SCALE, bold=True)
    font_tag = get_font(11 * SCALE, bold=True)
    
    # Cabeçalho decorativo
    header_h = 100 * SCALE
    draw.rectangle([0, 0, W, header_h], fill=(30, 41, 59, 255)) # Slate 800
    
    # Linha de destaque no cabeçalho
    draw.rectangle([0, header_h - 4*SCALE, W, header_h], fill=(37, 99, 235, 255)) # Blue 600
    
    # Título do Cabeçalho
    title_text = "DIAGRAMA DE BLOCOS: CÁLCULO DE MÉDIA E SITUAÇÃO DO ALUNO"
    sub_text = "Disciplina: Lógica e Matemática Computacional  |  Aluno: Bruno Cardoso De Oliveira Souza  |  RA: 8447403702"
    
    # Centralizar textos do cabeçalho
    t_bbox = draw.textbbox((0, 0), title_text, font=font_title)
    tw = t_bbox[2] - t_bbox[0]
    draw.text(((W - tw) / 2, 22 * SCALE), title_text, font=font_title, fill=(255, 255, 255, 255))
    
    s_bbox = draw.textbbox((0, 0), sub_text, font=font_sub)
    sw = s_bbox[2] - s_bbox[0]
    draw.text(((W - sw) / 2, 58 * SCALE), sub_text, font=font_sub, fill=(203, 213, 225, 255))
    
    # Funções de desenho de formas com sombra suave
    def draw_shadow(box, radius=8*SCALE):
        x0, y0, x1, y1 = box
        s_box = [x0 + 3*SCALE, y0 + 3*SCALE, x1 + 3*SCALE, y1 + 3*SCALE]
        draw.rounded_rectangle(s_box, radius=radius, fill=(226, 232, 240, 200))

    def draw_terminal(cx, cy, w, h, text, color_fill, color_border, tag="TERMINADOR"):
        box = [cx - w//2, cy - h//2, cx + w//2, cy + h//2]
        draw_shadow(box, radius=h//2)
        draw.rounded_rectangle(box, radius=h//2, fill=color_fill, outline=color_border, width=2*SCALE)
        
        # Tag
        tb = draw.textbbox((0, 0), tag, font=font_tag)
        draw.text((cx - (tb[2]-tb[0])//2, cy - 20*SCALE), tag, font=font_tag, fill=color_border)
        
        # Texto
        tb2 = draw.textbbox((0, 0), text, font=font_block_title)
        draw.text((cx - (tb2[2]-tb2[0])//2, cy - 4*SCALE), text, font=font_block_title, fill=(15, 23, 42, 255))

    def draw_process(cx, cy, w, h, title, detail, color_fill, color_border, tag="PROCESSO"):
        box = [cx - w//2, cy - h//2, cx + w//2, cy + h//2]
        draw_shadow(box, radius=6*SCALE)
        draw.rounded_rectangle(box, radius=6*SCALE, fill=color_fill, outline=color_border, width=2*SCALE)
        
        # Tag
        tb = draw.textbbox((0, 0), tag, font=font_tag)
        draw.text((cx - (tb[2]-tb[0])//2, cy - 22*SCALE), tag, font=font_tag, fill=color_border)
        
        # Título
        tb2 = draw.textbbox((0, 0), title, font=font_block_title)
        draw.text((cx - (tb2[2]-tb2[0])//2, cy - 6*SCALE), title, font=font_block_title, fill=(15, 23, 42, 255))
        
        # Detalhe
        tb3 = draw.textbbox((0, 0), detail, font=font_block_text)
        draw.text((cx - (tb3[2]-tb3[0])//2, cy + 12*SCALE), detail, font=font_block_text, fill=(51, 65, 85, 255))

    def draw_io(cx, cy, w, h, title, detail, color_fill, color_border, tag="ENTRADA / SAÍDA"):
        # Paralelogramo (padrão ISO para Entrada e Saída de dados)
        slant = 22 * SCALE
        x0, y0, x1, y1 = cx - w//2, cy - h//2, cx + w//2, cy + h//2
        points = [
            (x0 + slant, y0),
            (x1, y0),
            (x1 - slant, y1),
            (x0, y1)
        ]
        # Sombra
        s_points = [(p[0] + 3*SCALE, p[1] + 3*SCALE) for p in points]
        draw.polygon(s_points, fill=(226, 232, 240, 200))
        draw.polygon(points, fill=color_fill, outline=color_border)
        # Linhas de contorno espessas
        draw.line(points + [points[0]], fill=color_border, width=2*SCALE)
        
        # Tag
        tb = draw.textbbox((0, 0), tag, font=font_tag)
        draw.text((cx - (tb[2]-tb[0])//2, cy - 22*SCALE), tag, font=font_tag, fill=color_border)
        
        # Título
        tb2 = draw.textbbox((0, 0), title, font=font_block_title)
        draw.text((cx - (tb2[2]-tb2[0])//2, cy - 6*SCALE), title, font=font_block_title, fill=(15, 23, 42, 255))
        
        # Detalhe
        tb3 = draw.textbbox((0, 0), detail, font=font_block_text)
        draw.text((cx - (tb3[2]-tb3[0])//2, cy + 12*SCALE), detail, font=font_block_text, fill=(51, 65, 85, 255))

    def draw_decision(cx, cy, w, h, title, detail, color_fill, color_border, tag="DECISÃO"):
        # Losango
        points = [
            (cx, cy - h//2),
            (cx + w//2, cy),
            (cx, cy + h//2),
            (cx - w//2, cy)
        ]
        s_points = [(p[0] + 3*SCALE, p[1] + 3*SCALE) for p in points]
        draw.polygon(s_points, fill=(226, 232, 240, 200))
        draw.polygon(points, fill=color_fill, outline=color_border)
        draw.line(points + [points[0]], fill=color_border, width=2*SCALE)
        
        # Tag
        tb = draw.textbbox((0, 0), tag, font=font_tag)
        draw.text((cx - (tb[2]-tb[0])//2, cy - 24*SCALE), tag, font=font_tag, fill=color_border)
        
        # Título
        tb2 = draw.textbbox((0, 0), title, font=font_block_title)
        draw.text((cx - (tb2[2]-tb2[0])//2, cy - 6*SCALE), title, font=font_block_title, fill=(15, 23, 42, 255))
        
        # Detalhe
        tb3 = draw.textbbox((0, 0), detail, font=font_block_text)
        draw.text((cx - (tb3[2]-tb3[0])//2, cy + 14*SCALE), detail, font=font_block_text, fill=(51, 65, 85, 255))

    def draw_arrow_down(x, y_start, y_end, color=(71, 85, 105, 255)):
        draw.line([(x, y_start), (x, y_end)], fill=color, width=2*SCALE)
        # Ponta de seta
        ah = 8 * SCALE
        aw = 6 * SCALE
        draw.polygon([(x, y_end), (x - aw, y_end - ah), (x + aw, y_end - ah)], fill=color)

    # Cores temáticas
    C_START = ((240, 253, 244, 255), (22, 163, 74, 255))      # Verde (Início)
    C_END   = ((254, 242, 242, 255), (220, 38, 38, 255))     # Vermelho (Fim)
    C_PROC  = ((239, 246, 255, 255), (37, 99, 235, 255))     # Azul (Processamento)
    C_IO    = ((250, 245, 255, 255), (147, 51, 234, 255))    # Roxo (Entrada/Saída)
    C_DEC   = ((255, 251, 235, 255), (217, 119, 6, 255))     # Amarelo/Laranja (Decisão)
    C_APROV = ((236, 253, 245, 255), (5, 150, 105, 255))     # Verde esmeralda
    C_REPR  = ((255, 241, 242, 255), (225, 29, 72, 255))     # Rosa avermelhado

    # Centro vertical principal
    CX = W // 2
    
    # Coordenadas e blocos (Passo a passo vertical)
    # y positions
    y_inicio = 140 * SCALE
    y_decl   = 225 * SCALE
    y_pedir1 = 320 * SCALE
    y_ler1   = 415 * SCALE
    y_pedir2 = 510 * SCALE
    y_ler2   = 605 * SCALE
    y_calc   = 700 * SCALE
    y_exib_m = 795 * SCALE
    y_decis  = 920 * SCALE
    
    # 1. INÍCIO
    draw_terminal(CX, y_inicio, 320*SCALE, 54*SCALE, "INÍCIO", C_START[0], C_START[1], "INÍCIO DO FLUXO")
    draw_arrow_down(CX, y_inicio + 27*SCALE, y_decl - 33*SCALE)
    
    # 2. DECLARAÇÃO DE VARIÁVEIS
    draw_process(CX, y_decl, 440*SCALE, 66*SCALE, "Declaração de Variáveis", "nota1, nota2, media : Real", C_PROC[0], C_PROC[1], "DEFINIÇÃO DE DADOS")
    draw_arrow_down(CX, y_decl + 33*SCALE, y_pedir1 - 33*SCALE)
    
    # 3. PEDIR NOTA DA PROVA 1
    draw_io(CX, y_pedir1, 460*SCALE, 66*SCALE, "Pedir Nota da Prova 1", 'Exibir: "Informe a nota da Prova 1:"', C_IO[0], C_IO[1], "SAÍDA DE DADOS")
    draw_arrow_down(CX, y_pedir1 + 33*SCALE, y_ler1 - 33*SCALE)
    
    # 4. LER NOTA DA PROVA 1
    draw_io(CX, y_ler1, 420*SCALE, 66*SCALE, "Leitura da Prova 1", "Ler teclado: nota1", C_IO[0], C_IO[1], "ENTRADA DE DADOS")
    draw_arrow_down(CX, y_ler1 + 33*SCALE, y_pedir2 - 33*SCALE)
    
    # 5. PEDIR NOTA DA PROVA 2
    draw_io(CX, y_pedir2, 460*SCALE, 66*SCALE, "Pedir Nota da Prova 2", 'Exibir: "Informe a nota da Prova 2:"', C_IO[0], C_IO[1], "SAÍDA DE DADOS")
    draw_arrow_down(CX, y_pedir2 + 33*SCALE, y_ler2 - 33*SCALE)
    
    # 6. LER NOTA DA PROVA 2
    draw_io(CX, y_ler2, 420*SCALE, 66*SCALE, "Leitura da Prova 2", "Ler teclado: nota2", C_IO[0], C_IO[1], "ENTRADA DE DADOS")
    draw_arrow_down(CX, y_ler2 + 33*SCALE, y_calc - 33*SCALE)
    
    # 7. CALCULAR A MÉDIA
    draw_process(CX, y_calc, 440*SCALE, 66*SCALE, "Cálculo da Média Aritmética", "media = (nota1 + nota2) / 2", C_PROC[0], C_PROC[1], "PROCESSAMENTO")
    draw_arrow_down(CX, y_calc + 33*SCALE, y_exib_m - 33*SCALE)
    
    # 8. EXIBIR A MÉDIA FINAL
    draw_io(CX, y_exib_m, 460*SCALE, 66*SCALE, "Exibir Média Final", 'Exibir: "Média Final: ", media', C_IO[0], C_IO[1], "SAÍDA DE DADOS")
    draw_arrow_down(CX, y_exib_m + 33*SCALE, y_decis - 60*SCALE)
    
    # 9. DECISÃO CONDICIONAL (media >= 6.0)
    w_dec = 380 * SCALE
    h_dec = 120 * SCALE
    draw_decision(CX, y_decis, w_dec, h_dec, "Média >= 6.0 ?", "Condição de Aprovação", C_DEC[0], C_DEC[1], "ESTRUTURA DE DECISÃO")
    
    # RAMIFICAÇÕES:
    # Esquerda: SIM (Aprovado)
    # Direita: NÃO (Reprovado)
    offset_x = 340 * SCALE
    y_situacao = 1045 * SCALE
    
    cx_sim = CX - offset_x
    cx_nao = CX + offset_x
    
    # Linha para a esquerda (SIM)
    pt_dec_left = (CX - w_dec//2, y_decis)
    draw.line([pt_dec_left, (cx_sim, y_decis), (cx_sim, y_situacao - 33*SCALE)], fill=(22, 163, 74, 255), width=2*SCALE)
    # Seta descendo
    draw.polygon([(cx_sim, y_situacao - 33*SCALE), 
                   (cx_sim - 6*SCALE, y_situacao - 41*SCALE), 
                   (cx_sim + 6*SCALE, y_situacao - 41*SCALE)], fill=(22, 163, 74, 255))
    
    # Badge "SIM (media >= 6)" posicionado fora do losango, acima do ramo esquerdo
    sim_label = "SIM (media >= 6)"
    sb = draw.textbbox((0, 0), sim_label, font=font_label)
    sw_lbl, sh_lbl = sb[2] - sb[0], sb[3] - sb[1]
    pad_x, pad_y = 10 * SCALE, 6 * SCALE
    sim_x1 = CX - w_dec//2 - 8*SCALE
    sim_x0 = sim_x1 - (sw_lbl + 2 * pad_x)
    sim_y1 = y_decis - 8*SCALE
    sim_y0 = sim_y1 - (sh_lbl + 2 * pad_y)
    draw.rounded_rectangle([sim_x0, sim_y0, sim_x1, sim_y1], radius=4*SCALE, fill=(220, 252, 231, 255), outline=(22, 163, 74, 255), width=SCALE)
    draw.text((sim_x0 + pad_x - sb[0], sim_y0 + pad_y - sb[1]), sim_label, font=font_label, fill=(22, 163, 74, 255))
    
    # Linha para a direita (NÃO)
    pt_dec_right = (CX + w_dec//2, y_decis)
    draw.line([pt_dec_right, (cx_nao, y_decis), (cx_nao, y_situacao - 33*SCALE)], fill=(220, 38, 38, 255), width=2*SCALE)
    # Seta descendo
    draw.polygon([(cx_nao, y_situacao - 33*SCALE), 
                   (cx_nao - 6*SCALE, y_situacao - 41*SCALE), 
                   (cx_nao + 6*SCALE, y_situacao - 41*SCALE)], fill=(220, 38, 38, 255))
    
    # Badge "NÃO (media < 6)" posicionado fora do losango, acima do ramo direito
    nao_label = "NÃO (media < 6)"
    nb = draw.textbbox((0, 0), nao_label, font=font_label)
    nw_lbl, nh_lbl = nb[2] - nb[0], nb[3] - nb[1]
    nao_x0 = CX + w_dec//2 + 8*SCALE
    nao_x1 = nao_x0 + (nw_lbl + 2 * pad_x)
    nao_y1 = y_decis - 8*SCALE
    nao_y0 = nao_y1 - (nh_lbl + 2 * pad_y)
    draw.rounded_rectangle([nao_x0, nao_y0, nao_x1, nao_y1], radius=4*SCALE, fill=(254, 226, 226, 255), outline=(220, 38, 38, 255), width=SCALE)
    draw.text((nao_x0 + pad_x - nb[0], nao_y0 + pad_y - nb[1]), nao_label, font=font_label, fill=(220, 38, 38, 255))
    
    # 10A. BLOCO APROVADO
    draw_io(cx_sim, y_situacao, 360*SCALE, 66*SCALE, "Situação: APROVADO", 'Exibir: "Aluno Aprovado!"', C_APROV[0], C_APROV[1], "SAÍDA CONDICIONAL")
    
    # 10B. BLOCO REPROVADO
    draw_io(cx_nao, y_situacao, 360*SCALE, 66*SCALE, "Situação: REPROVADO", 'Exibir: "Aluno Reprovado!"', C_REPR[0], C_REPR[1], "SAÍDA CONDICIONAL")
    
    # Ponto de junção e FIM
    y_join = 1140 * SCALE
    y_fim  = 1220 * SCALE
    
    # Conexão do APROVADO ao ponto de junção
    draw.line([(cx_sim, y_situacao + 33*SCALE), (cx_sim, y_join), (CX - 12*SCALE, y_join)], fill=(71, 85, 105, 255), width=2*SCALE)
    # Conexão do REPROVADO ao ponto de junção
    draw.line([(cx_nao, y_situacao + 33*SCALE), (cx_nao, y_join), (CX + 12*SCALE, y_join)], fill=(71, 85, 105, 255), width=2*SCALE)
    
    # Conector circular (padrão de convergência)
    con_r = 10 * SCALE
    draw.ellipse([CX - con_r, y_join - con_r, CX + con_r, y_join + con_r], fill=(241, 245, 249, 255), outline=(71, 85, 105, 255), width=2*SCALE)
    
    # Seta descendo para o FIM
    draw_arrow_down(CX, y_join + con_r, y_fim - 27*SCALE)
    
    # 11. BLOCO FIM
    draw_terminal(CX, y_fim, 320*SCALE, 54*SCALE, "FIM", C_END[0], C_END[1], "FIM DO FLUXO")
    
    # Caixa informativa inferior (Legenda e Regras de Negócio)
    legend_y = 1290 * SCALE
    legend_w = 1000 * SCALE
    legend_h = 130 * SCALE
    legend_box = [CX - legend_w//2, legend_y, CX + legend_w//2, legend_y + legend_h]
    
    draw_shadow(legend_box, radius=8*SCALE)
    draw.rounded_rectangle(legend_box, radius=8*SCALE, fill=(255, 255, 255, 255), outline=(203, 213, 225, 255), width=SCALE)
    
    # Título da legenda
    font_leg_title = get_font(13 * SCALE, bold=True)
    font_leg_item = get_font(11 * SCALE, bold=False)
    
    draw.text((CX - legend_w//2 + 20*SCALE, legend_y + 12*SCALE), "LEGENDA TÉCNICA E REGRAS DE CONFORMIDADE (NORMA ISO 5807 / ANSI)", font=font_leg_title, fill=(30, 41, 59, 255))
    
    leg_items = [
        "• Terminadores (Ovais): Delimitam o início e o término da rotina computacional.",
        "• Processamento (Retângulos): Operações internas como declaração de variáveis e cálculo da média aritmética.",
        "• Entrada/Saída de Dados (Paralelogramos): Interações de exibição de prompts e captura de dados fornecidos pelo usuário.",
        "• Decisão Condicional (Losango): Avaliação da expressão lógica (media >= 6.0), direcionando o fluxo com base em valor Booleano.",
        "• Critério de Avaliação: Média >= 6.0 -> Aprovado  |  Média < 6.0 -> Reprovado (conforme diretrizes do roteiro)."
    ]
    for idx, item in enumerate(leg_items):
        draw.text((CX - legend_w//2 + 20*SCALE, legend_y + (38 + idx * 17)*SCALE), item, font=font_leg_item, fill=(71, 85, 105, 255))
        
    # Crop da imagem para remover espaço em branco excessivo na parte inferior
    crop_h = legend_y + legend_h + 30*SCALE
    img_cropped = img.crop((0, 0, W, crop_h))
    
    # Redimensionamento suave para manter alta resolução compactada (qualidade retina)
    final_img = img_cropped.resize((W // SCALE, int(crop_h // SCALE)), Image.Resampling.LANCZOS)
    final_img.save(output_path, dpi=(300, 300))
    print(f"Diagrama gerado com sucesso em: {output_path} (Tamanho: {final_img.size})")

if __name__ == "__main__":
    draw_flowchart()

