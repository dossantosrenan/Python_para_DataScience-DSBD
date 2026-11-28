"""Gera relatorio explicativo e caderno de solucoes da Aula 03."""

from pathlib import Path
from xml.sax.saxutils import escape

from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import mm
from reportlab.platypus import (
    PageBreak,
    Paragraph,
    Preformatted,
    SimpleDocTemplate,
    Spacer,
)


PASTA = Path(__file__).resolve().parent
PASTA_ATIVIDADES = PASTA / "atividades"
AVISO = (
    "Material didatico de apoio elaborado com suporte de IA. "
    "Confira os conceitos, execute os exemplos e adapte a solucao "
    "com suas proprias palavras antes de qualquer entrega."
)


def criar_estilos():
    estilos = getSampleStyleSheet()
    estilos.add(
        ParagraphStyle(
            name="Capa",
            parent=estilos["Title"],
            alignment=TA_CENTER,
            fontSize=21,
            leading=27,
            textColor=colors.HexColor("#15324B"),
            spaceAfter=12,
        )
    )
    estilos.add(
        ParagraphStyle(
            name="Subtitulo",
            parent=estilos["Normal"],
            alignment=TA_CENTER,
            fontSize=11,
            leading=16,
            textColor=colors.HexColor("#3A596F"),
            spaceAfter=10,
        )
    )
    estilos.add(
        ParagraphStyle(
            name="Texto",
            parent=estilos["BodyText"],
            fontSize=9.5,
            leading=14,
            spaceAfter=7,
        )
    )
    estilos.add(
        ParagraphStyle(
            name="Secao",
            parent=estilos["Heading1"],
            fontSize=15,
            leading=19,
            textColor=colors.HexColor("#15324B"),
            spaceBefore=10,
            spaceAfter=7,
        )
    )
    estilos.add(
        ParagraphStyle(
            name="Subsecao",
            parent=estilos["Heading2"],
            fontSize=11.5,
            leading=15,
            textColor=colors.HexColor("#286080"),
            spaceBefore=7,
            spaceAfter=5,
        )
    )
    estilos.add(
        ParagraphStyle(
            name="Aviso",
            parent=estilos["BodyText"],
            fontSize=8,
            leading=11,
            textColor=colors.HexColor("#7A3E00"),
            backColor=colors.HexColor("#FFF2D8"),
            borderColor=colors.HexColor("#E2B65C"),
            borderWidth=0.5,
            borderPadding=7,
            spaceBefore=8,
            spaceAfter=10,
        )
    )
    estilos.add(
        ParagraphStyle(
            name="Codigo",
            fontName="Courier",
            fontSize=6.8,
            leading=8.2,
            leftIndent=5,
            rightIndent=5,
            borderColor=colors.HexColor("#D4DEE5"),
            borderWidth=0.4,
            borderPadding=6,
            backColor=colors.HexColor("#F5F7F9"),
            spaceBefore=4,
            spaceAfter=8,
        )
    )
    return estilos


def paragrafo(texto, estilo):
    return Paragraph(texto, estilo)


def adicionar_textos(historia, estilo, paragrafos):
    for texto in paragrafos:
        historia.append(paragrafo(texto, estilo))


def rodape(canvas, documento):
    canvas.saveState()
    canvas.setStrokeColor(colors.HexColor("#D4DEE5"))
    canvas.line(18 * mm, 15 * mm, 192 * mm, 15 * mm)
    canvas.setFont("Helvetica", 8)
    canvas.setFillColor(colors.HexColor("#526574"))
    canvas.drawString(18 * mm, 10 * mm, "Aula 03 - Python para Data Science")
    canvas.drawRightString(192 * mm, 10 * mm, f"Pagina {documento.page}")
    canvas.restoreState()


def criar_relatorio(estilos):
    destino = PASTA / "Relatorio_Explicativo_Aula_03.pdf"
    documento = SimpleDocTemplate(
        str(destino),
        pagesize=A4,
        rightMargin=18 * mm,
        leftMargin=18 * mm,
        topMargin=18 * mm,
        bottomMargin=21 * mm,
        title="Relatorio Explicativo - Aula 03 de Python para Data Science",
        author="Material didatico de apoio",
    )
    h = []
    h.append(Spacer(1, 20 * mm))
    h.append(paragrafo("Relatorio explicativo", estilos["Capa"]))
    h.append(paragrafo("Aula 03 - Python para Data Science", estilos["Subtitulo"]))
    h.append(paragrafo("Lacos, estruturas de dados e funcoes", estilos["Subtitulo"]))
    h.append(Spacer(1, 14 * mm))
    h.append(paragrafo(escape(AVISO), estilos["Aviso"]))
    h.append(Spacer(1, 8 * mm))
    h.append(
        paragrafo(
            "Este caderno organiza os conceitos apresentados nos slides e "
            "mostra como eles se conectam a pequenos problemas de registro "
            "e analise de vendas.",
            estilos["Texto"],
        )
    )
    h.append(PageBreak())

    secoes = [
        (
            "1. Objetivo da aula",
            [
                "A aula apresenta tres recursos centrais para construir programas "
                "que processam conjuntos de dados: repeticao, estruturas de dados "
                "e funcoes. A ideia e sair de instrucoes isoladas e chegar a um "
                "programa que coleta varios registros, organiza-os e calcula "
                "indicadores reutilizaveis.",
                "O exemplo de vendas e apropriado para Data Science porque os "
                "dados chegam como registros, precisam ser armazenados de forma "
                "consistente e depois resumidos por medidas como total, media, "
                "quantidade e maior valor.",
            ],
        ),
        (
            "2. Estruturas de repeticao",
            [
                "<b>while</b> repete um bloco enquanto uma condicao for verdadeira. "
                "E util quando nao se sabe antecipadamente quantas tentativas "
                "serao necessarias, como solicitar uma senha ate que esteja "
                "correta. A condicao precisa eventualmente se tornar falsa; caso "
                "contrario, ocorre um laco infinito.",
                "<b>for</b> percorre os elementos de uma sequencia ou os valores "
                "produzidos por <font name='Courier'>range</font>. E a escolha "
                "natural quando a quantidade de repeticoes e conhecida, como ler "
                "cinco temperaturas. <font name='Courier'>range(1, 6)</font> "
                "produz 1, 2, 3, 4 e 5: o limite final nao e incluido.",
                "Em cada repeticao, a indentacao define o bloco executado. "
                "Variaveis acumuladoras, como <font name='Courier'>total</font>, "
                "devem ser inicializadas antes do laco. Em um cadastro, "
                "<font name='Courier'>append</font> acrescenta cada novo valor "
                "a lista.",
            ],
        ),
        (
            "3. Estruturas de dados",
            [
                "<b>Lista (list):</b> sequencia ordenada e mutavel. Permite "
                "adicionar, remover e alterar elementos. Indices comecam em "
                "zero; <font name='Courier'>vendas[0]</font> e o primeiro "
                "elemento. Metodos comuns incluem <font name='Courier'>append</font>, "
                "<font name='Courier'>remove</font>, <font name='Courier'>sort</font> "
                "e <font name='Courier'>pop</font>. A funcao "
                "<font name='Courier'>len</font> devolve a quantidade.",
                "<b>Tupla (tuple):</b> sequencia ordenada e imutavel. E indicada "
                "para um conjunto fixo, como as cinco categorias do exercicio. "
                "A tupla impede a substituicao direta de seus itens, embora "
                "valores mutaveis armazenados dentro dela possam ter estado "
                "interno alterado.",
                "<b>Dicionario (dict):</b> associa chaves a valores. Um registro "
                "de produto pode mapear <font name='Courier'>nome</font>, "
                "<font name='Courier'>preco_unitario</font> e "
                "<font name='Courier'>quantidade</font>. Acesso por chave torna "
                "o codigo mais legivel que depender da posicao de cada campo. "
                "As chaves devem ser unicas e hashable.",
                "<b>Conjunto (set):</b> colecao sem repeticoes, util para "
                "unicidade e operacoes de conjuntos. A aula o cita entre as "
                "estruturas nativas, mas concentra os exemplos em listas, tuplas "
                "e dicionarios.",
            ],
        ),
        (
            "4. Combinar listas e registros",
            [
                "Uma lista de dicionarios representa uma colecao de registros "
                "homogeneos. Por exemplo, cada venda pode ter produto, "
                "quantidade e preco unitario. A lista cresce conforme novas "
                "vendas sao cadastradas e cada dicionario guarda os campos de "
                "uma venda.",
                "O valor financeiro de um registro e quantidade multiplicada "
                "pelo preco unitario. Para obter o faturamento total, percorre-se "
                "a lista e soma-se esse resultado em um acumulador. Para contar "
                "unidades, soma-se a quantidade; isso e diferente de contar os "
                "registros, que e o tamanho da lista.",
                "A distincao e importante: tres registros de venda podem "
                "representar seis ou mais produtos. Ticket medio por registro "
                "e faturamento dividido pelo numero de vendas, nao pelo numero "
                "de unidades.",
            ],
        ),
        (
            "5. Funcoes: organizacao, parametros e retorno",
            [
                "Uma funcao e definida com <font name='Courier'>def</font>. "
                "O nome deve indicar a tarefa; os parametros recebem os dados "
                "necessarios. Uma funcao sem parametros pode executar uma acao "
                "fixa; outra pode receber a lista de vendas.",
                "<font name='Courier'>return</font> devolve um valor ao codigo "
                "que chamou a funcao e encerra sua execucao. "
                "<font name='Courier'>print</font> apenas mostra algo na tela. "
                "Uma funcao que calcula faturamento deve retornar o numero, "
                "para que ele possa ser reutilizado, e a camada principal decide "
                "como exibi-lo.",
                "Separar calculo e exibicao facilita testes e reutilizacao. "
                "Funcoes como calcular faturamento, quantidade, ticket medio "
                "e maior venda recebem os mesmos registros, sem precisar "
                "repetir a logica no relatorio.",
            ],
        ),
        (
            "6. Leitura do codigo fornecido ex03.py",
            [
                "O script anexado solicita nome, idade e media do aluno. "
                "<font name='Courier'>input</font> sempre devolve texto; "
                "<font name='Courier'>int</font> converte idade para inteiro e "
                "<font name='Courier'>float</font> converte a media para numero "
                "com casas decimais. A f-string insere esses valores numa "
                "mensagem e <font name='Courier'>:.2f</font> exibe a media com "
                "duas casas decimais.",
                "O arquivo apresenta caracteres corrompidos em palavras "
                "acentuadas (por exemplo, sequencias como "
                "<font name='Courier'>mÃ©dia</font>). Isso e um problema de "
                "codificacao do arquivo/texto, nao da conversao numerica. "
                "Salvar o fonte como UTF-8 e digitar novamente os textos "
                "acentuados corrige a apresentacao.",
                "O programa tambem nao trata entradas como idade nao numerica. "
                "Uma melhoria opcional seria capturar <font name='Courier'>ValueError</font> "
                "e pedir novamente, mantendo o exemplo inicial simples.",
            ],
        ),
        (
            "7. Exercicios da aula: encadeamento das ideias",
            [
                "Os exercicios 1 a 3 trabalham com uma lista de valores: coleta "
                "repetitiva, estatisticas basicas e classificacao pela meta de "
                "R$ 500,00. A comparacao da meta usa maior ou igual; assim, uma "
                "venda exatamente igual a R$ 500,00 atinge a meta.",
                "O exercicio 4 usa tupla para categorias fixas e verifica o "
                "indice antes do acesso. A solucao de referencia usa indices "
                "Python de 0 a 4. O exercicio 5 armazena campos de um produto "
                "em um dicionario.",
                "Os exercicios 6 e 7 constroem uma lista de dicionarios e "
                "calculam valor de cada venda, faturamento e unidades. Os "
                "exercicios 8 e 9 extraem os calculos para funcoes com retorno. "
                "O exercicio 10 reune os resultados num relatorio gerencial.",
            ],
        ),
        (
            "8. Conferencia dos resultados de referencia",
            [
                "Para <font name='Courier'>[150, 350, 280, 500, 720]</font>, "
                "o total e R$ 2.000,00, a media e R$ 400,00, o maior valor e "
                "R$ 720,00 e o menor e R$ 150,00. Com meta de R$ 500,00, "
                "duas de cinco vendas atingem a meta, ou 40%.",
                "Nos exemplos dos exercicios 6 a 10, os tres registros sao: "
                "Sensor (2 x R$ 150,00), Motor (1 x R$ 850,00) e Controlador "
                "(3 x R$ 420,00). Os valores por registro sao R$ 300,00, "
                "R$ 850,00 e R$ 1.260,00. Assim, faturamento = R$ 2.410,00, "
                "unidades = 6, ticket medio = R$ 803,33 e maior registro = "
                "Controlador, R$ 1.260,00.",
            ],
        ),
        (
            "9. Boas praticas e limites",
            [
                "Verifique entradas antes de calcular: texto convertido para "
                "numero pode gerar <font name='Courier'>ValueError</font>; "
                "listas vazias nao tem media, minimo ou maximo. Nos exemplos, "
                "as funcoes de media devolvem zero para lista vazia e a funcao "
                "de maior venda sinaliza lista vazia com erro.",
                "Em aplicacoes financeiras reais, valores monetarios devem "
                "usar uma representacao decimal apropriada, em vez de depender "
                "de arredondamentos binarios de <font name='Courier'>float</font>. "
                "Aqui, float e mantido para acompanhar o nivel introdutorio "
                "da aula.",
                "O ultimo bloco dos slides anuncia um projeto de dashboard "
                "com K-Means. Os slides fornecidos nao trazem detalhes textuais "
                "suficientes para descrever requisitos, dados ou etapas desse "
                "projeto; por isso, este relatorio nao presume esses detalhes.",
            ],
        ),
        (
            "10. Roteiro para estudar",
            [
                "1) Execute os exemplos e observe como cada repeticao altera "
                "a lista ou o acumulador. 2) Mude os valores e confira os "
                "indicadores manualmente. 3) Tente explicar por que cada "
                "campo pertence a lista, tupla ou dicionario. 4) Troque "
                "<font name='Courier'>print</font> por "
                "<font name='Courier'>return</font> nas funcoes de calculo e "
                "observe a diferenca. 5) Teste casos-limite: lista vazia, "
                "indice fora do intervalo e valor exatamente igual a meta.",
            ],
        ),
    ]

    for titulo, textos in secoes:
        h.append(paragrafo(titulo, estilos["Secao"]))
        adicionar_textos(h, estilos["Texto"], textos)

    documento.build(h, onFirstPage=rodape, onLaterPages=rodape)
    return destino


ENUNCIADOS = [
    (
        "Exercicio 1 - cadastrar cinco vendas",
        "Solicitar cinco valores, guardar numa lista, exibir as vendas e "
        "informar quantas foram cadastradas.",
        "O for com range(1, 6) controla as cinco leituras; append inclui cada "
        "valor na lista. len informa quantos registros existem.",
    ),
    (
        "Exercicio 2 - indicadores de vendas",
        "Calcular total, media, maior e menor valor para a lista de exemplo "
        "dos slides.",
        "sum e len calculam total e quantidade. A media e total dividido "
        "pela quantidade; max e min localizam os extremos.",
    ),
    (
        "Exercicio 3 - meta de vendas",
        "Separar vendas que atingiram R$ 500,00 das que ficaram abaixo, contar "
        "as primeiras e calcular seu percentual.",
        "A condicao valor >= meta inclui exatamente R$ 500,00. O percentual "
        "e quantidade atingida dividida pela quantidade total, vezes 100.",
    ),
    (
        "Exercicio 4 - tupla de categorias",
        "Guardar cinco categorias fixas numa tupla, exibi-las e validar o "
        "indice informado antes de selecionar uma categoria.",
        "A tupla preserva uma colecao fixa. enumerate mostra os indices "
        "Python, de zero a quatro; a verificacao do intervalo evita IndexError.",
    ),
    (
        "Exercicio 5 - dicionario de produto",
        "Solicitar codigo, nome, categoria, preco e estoque; armazenar os "
        "campos num dicionario e exibir o cadastro.",
        "As chaves nomeadas tornam explicita a relacao entre cada dado e seu "
        "significado. Preco vira float e estoque vira int.",
    ),
    (
        "Exercicio 6 - lista de tres vendas",
        "Cadastrar tres registros contendo produto, quantidade e preco "
        "unitario; cada registro e dicionario dentro de uma lista.",
        "O laco cria um dicionario por venda e append o inclui na colecao. "
        "A lista acomoda varios registros do mesmo formato.",
    ),
    (
        "Exercicio 7 - faturamento e unidades",
        "Para cada venda, calcular quantidade vezes preco unitario e, ao final, "
        "somar faturamento e unidades vendidas.",
        "Dois acumuladores mantem grandezas diferentes: dinheiro e quantidade "
        "de produtos. Nao confundir numero de registros com unidades.",
    ),
    (
        "Exercicio 8 - funcoes de indicadores",
        "Implementar funcoes que retornem faturamento, quantidade e ticket "
        "medio por registro.",
        "Cada funcao recebe vendas. return entrega o resultado ao chamador; "
        "ticket medio divide faturamento pelo numero de registros.",
    ),
    (
        "Exercicio 9 - maior venda",
        "Criar identificar_maior_venda(vendas), retornando nome do produto e "
        "valor total do registro mais alto.",
        "max escolhe o registro com maior quantidade vezes preco unitario. "
        "A funcao retorna o par produto e valor; lista vazia e rejeitada.",
    ),
    (
        "Exercicio 10 - relatorio gerencial",
        "Exibir quantidade de registros, unidades, faturamento, ticket medio "
        "e produto/valor da maior venda.",
        "O relatorio combina as funcoes anteriores e deixa calculos separados "
        "da exibicao.",
    ),
]


def criar_resolucao(estilos):
    destino = PASTA / "Resolucao_Atividades_Aula_03.pdf"
    documento = SimpleDocTemplate(
        str(destino),
        pagesize=A4,
        rightMargin=15 * mm,
        leftMargin=15 * mm,
        topMargin=16 * mm,
        bottomMargin=21 * mm,
        title="Resolucao comentada das atividades - Aula 03",
        author="Material didatico de apoio",
    )
    h = [
        Spacer(1, 12 * mm),
        paragrafo("Resolucao comentada das atividades", estilos["Capa"]),
        paragrafo("Aula 03 - Python para Data Science", estilos["Subtitulo"]),
        paragrafo(escape(AVISO), estilos["Aviso"]),
        paragrafo(
            "Os exemplos abaixo usam entradas ilustrativas nas atividades "
            "posteriores ao cadastro, para facilitar a execucao independente "
            "de cada arquivo. Substitua esses dados pelas vendas da atividade "
            "anterior quando estiver praticando o fluxo completo.",
            estilos["Texto"],
        ),
    ]

    for numero, (titulo, enunciado, abordagem) in enumerate(ENUNCIADOS, start=1):
        h.append(paragrafo(titulo, estilos["Secao"]))
        adicionar_textos(
            h,
            estilos["Texto"],
            [f"<b>Pedido:</b> {escape(enunciado)}", f"<b>Raciocinio:</b> {escape(abordagem)}"],
        )
        caminho = PASTA_ATIVIDADES / f"exercicio_{numero:02d}.py"
        codigo = caminho.read_text(encoding="utf-8").rstrip()
        h.append(Preformatted(codigo, estilos["Codigo"]))
        if numero < len(ENUNCIADOS):
            h.append(Spacer(1, 3 * mm))

    documento.build(h, onFirstPage=rodape, onLaterPages=rodape)
    return destino


def main():
    estilos = criar_estilos()
    relatorio = criar_relatorio(estilos)
    resolucao = criar_resolucao(estilos)
    print(f"Relatorio criado: {relatorio}")
    print(f"Resolucao criada: {resolucao}")


if __name__ == "__main__":
    main()
