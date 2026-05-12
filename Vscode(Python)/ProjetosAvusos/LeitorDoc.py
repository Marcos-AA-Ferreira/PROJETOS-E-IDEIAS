import PyPDF2
from docx import Document
from odf.opendocument import load
from odf.text import P

# Função para ler PDF
def ler_pdf(caminho_pdf):
    with open(caminho_pdf, "rb") as file:
        reader = PyPDF2.PdfReader(file)
        texto = ""
        for pagina in range(len(reader.pages)):
            texto += reader.pages[pagina].extract_text()
        return texto

# Função para ler DOCX
def ler_docx(caminho_docx):
    doc = Document(caminho_docx)
    texto = ""
    for paragrafo in doc.paragraphs:
        texto += paragrafo.text + "\n"
    return texto

# Função para ler ODT
def ler_odt(caminho_odt):
    doc = load(caminho_odt)
    texto = ""
    for paragrafo in doc.getElementsByType(P):
        texto += paragrafo.firstChild.data + "\n"
    return texto

# Exemplo de uso
arquivo_pdf = "exemplo.pdf"
arquivo_docx = "exemplo.docx"
arquivo_odt = "exemplo.odt"

print("Texto do PDF:")
print(ler_pdf(arquivo_pdf))

print("\nTexto do DOCX:")
print(ler_docx(arquivo_docx))

print("\nTexto do ODT:")
print(ler_odt(arquivo_odt))