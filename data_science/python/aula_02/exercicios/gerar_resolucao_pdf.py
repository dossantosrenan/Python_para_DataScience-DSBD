from pathlib import Path

from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import mm
from reportlab.platypus import PageBreak, Paragraph, Preformatted, SimpleDocTemplate, Spacer


PASTA = Path(__file__).parent
ARQUIVO_PDF = PASTA / "Resolucao_Exercicios_Aula_02.pdf"

EXERCICIOS = [
    "Leia dois números e mostre o maior; informe também quando forem iguais.",
    "Leia o percentual de variação da produção e indique crescimento, queda ou estabilidade.",
    "Leia os preços médios de um carro em três anos e mostre o maior e o menor valor.",
    "Leia os preços de três produtos e indique o produto de menor preço.",
    "Calcule o valor a pagar por combustível, aplicando os descontos de acordo com o tipo e a quantidade.",
    "Compare as vendas de 2022 e 2023, calcule a variação percentual e mostre a sugestão correspondente.",
    "Faça uma calculadora simples com soma, subtração, multiplicação e divisão.",
    "Leia o nome do cliente e o valor da compra; calcule o desconto conforme a faixa de preço.",
    "Calcule e classifique o consumo de energia de uma máquina a partir da potência e das horas de uso.",
    "Calcule o percentual de atingimento da meta de um vendedor e classifique o resultado.",
    "Classifique a temperatura da máquina e exiba alerta para temperatura crítica.",
    "Emita um alerta se a temperatura passar de 80 °C ou a vibração passar de 15 mm/s.",
    "Confira o acesso usando o usuário admin e a senha 1234.",
    "Aplique desconto de 10% se a compra passar de R$ 500 ou se o cliente for VIP.",
    "Emita um alerta se a temperatura passar de 35 °C e a umidade ficar abaixo de 30%.",
    "Mostre os números de 1 a 100 usando while.",
    "Leia um número e mostre sua tabuada de 1 a 10 usando for.",
    "Leia dez números e mostre a soma.",
    "Leia as notas de cinco alunos e calcule a média da turma.",
    "Leia as temperaturas de dez máquinas, conte as acima de 80 °C e calcule a média.",
]


def adicionar_rodape(canvas, documento):
    canvas.saveState()
    canvas.setStrokeColor(colors.HexColor("#d9d9d9"))
    canvas.line(18 * mm, 16 * mm, 192 * mm, 16 * mm)
    canvas.setFont("Helvetica", 8)
    canvas.setFillColor(colors.HexColor("#666666"))
    canvas.drawString(18 * mm, 11 * mm, "Python para Data Science | Aula 02")
    canvas.drawRightString(192 * mm, 11 * mm, f"Página {documento.page}")
    canvas.restoreState()


def criar_pdf():
    estilos = getSampleStyleSheet()
    titulo = ParagraphStyle(
        "TituloCapa",
        parent=estilos["Title"],
        fontName="Helvetica-Bold",
        fontSize=23,
        leading=29,
        alignment=TA_CENTER,
        textColor=colors.HexColor("#b20d24"),
        spaceAfter=12,
    )
    subtitulo = ParagraphStyle(
        "Subtitulo",
        parent=estilos["Normal"],
        fontSize=11,
        leading=16,
        alignment=TA_CENTER,
        textColor=colors.HexColor("#424242"),
    )
    cabecalho = ParagraphStyle(
        "CabecalhoExercicio",
        parent=estilos["Heading1"],
        fontName="Helvetica-Bold",
        fontSize=16,
        leading=20,
        textColor=colors.HexColor("#b20d24"),
        spaceAfter=9,
    )
    enunciado = ParagraphStyle(
        "Enunciado",
        parent=estilos["BodyText"],
        fontSize=10,
        leading=15,
        spaceAfter=12,
    )
    codigo = ParagraphStyle(
        "Codigo",
        fontName="Courier",
        fontSize=7.6,
        leading=10,
        textColor=colors.HexColor("#202020"),
        backColor=colors.HexColor("#f2f3f4"),
        borderColor=colors.HexColor("#d8dadd"),
        borderWidth=0.5,
        borderPadding=8,
        leftIndent=0,
        rightIndent=0,
        spaceBefore=4,
    )

    documento = SimpleDocTemplate(
        str(ARQUIVO_PDF),
        pagesize=A4,
        rightMargin=18 * mm,
        leftMargin=18 * mm,
        topMargin=18 * mm,
        bottomMargin=23 * mm,
        title="Resolução dos exercícios - Python para Data Science, Aula 02",
        author="",
    )
    conteudo = [
        Spacer(1, 45 * mm),
        Paragraph("Resolução dos exercícios", titulo),
        Paragraph("Python para Data Science | Aula 02", subtitulo),
        Spacer(1, 8 * mm),
        Paragraph(
            "Soluções introdutórias sobre condicionais, operadores lógicos e estruturas de repetição.",
            subtitulo,
        ),
        PageBreak(),
    ]

    for numero, descricao in enumerate(EXERCICIOS, start=1):
        caminho_codigo = PASTA / f"exercicio_{numero:02}.py"
        codigo_fonte = caminho_codigo.read_text(encoding="utf-8").rstrip()
        conteudo.extend(
            [
                Paragraph(f"Exercício {numero}", cabecalho),
                Paragraph(descricao, enunciado),
                Preformatted(codigo_fonte, codigo, maxLineLength=106),
            ]
        )
        if numero < len(EXERCICIOS):
            conteudo.append(PageBreak())

    documento.build(conteudo, onFirstPage=adicionar_rodape, onLaterPages=adicionar_rodape)
    print(f"PDF criado em: {ARQUIVO_PDF}")


if __name__ == "__main__":
    criar_pdf()