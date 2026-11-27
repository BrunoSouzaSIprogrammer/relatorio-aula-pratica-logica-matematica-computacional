"""
Atualiza o Sumário automático e todos os campos do relatório DOCX via Microsoft Word
e exporta a versão correspondente em PDF.
"""

import os
import win32com.client


DOCX_NAME = "Relatorio_Aula_Pratica_Logica_Matematica_Computacional.docx"
PDF_NAME = "Relatorio_Aula_Pratica_Logica_Matematica_Computacional.pdf"


def atualizar_sumario_e_exportar_pdf(docx_path=DOCX_NAME, pdf_path=PDF_NAME):
    abs_docx = os.path.abspath(docx_path)
    abs_pdf = os.path.abspath(pdf_path)

    if not os.path.exists(abs_docx):
        raise FileNotFoundError(f"Arquivo DOCX não encontrado: {abs_docx}")

    word = win32com.client.DispatchEx("Word.Application")
    word.Visible = False
    word.DisplayAlerts = 0
    doc = None
    try:
        doc = word.Documents.Open(abs_docx)
        for i in range(1, doc.TablesOfContents.Count + 1):
            doc.TablesOfContents(i).Update()
        doc.Fields.Update()
        doc.Repaginate()
        doc.Save()
        # FileFormat=17 -> wdFormatPDF
        doc.SaveAs2(abs_pdf, FileFormat=17)
        print(f"Sumário atualizado em {abs_docx} ({doc.TablesOfContents.Count} TOC(s))")
        print(f"PDF exportado com sucesso em {abs_pdf}")
    finally:
        if doc is not None:
            doc.Close(SaveChanges=False)
        word.Quit()


if __name__ == "__main__":
    atualizar_sumario_e_exportar_pdf()
