"""Build transparent Portuguese replacements for verified disc-one UI textures."""
from pathlib import Path
import json
from PIL import Image, ImageDraw, ImageFont

R = Path(__file__).parent
SRC = R / 'disc1-textures'
OUT = R / 'textures-disc1-ptbr' / 'GGSEA4'
OUT.mkdir(parents=True, exist_ok=True)

TEXT = {
    'tex1_144x16_e7c1f73df70ddf74_2feb66695e6e3a5d_9': 'APERTE START',
    'tex1_132x14_b0399e4f0df8c68d_36322ae821c53dd2_9': 'Licenciado pela Nintendo',
    'tex1_379x39_182163dfe8190fcc_3e77e59f70be9fa4_9': 'KONAMI COMPUTER ENTERTAINMENT JAPAN\nAPRESENTA',
    'tex1_86x14_dfbd4f4b843ca2bf_9283a76b4d31ba24_9': 'INICIAR JOGO',
    'tex1_72x18_5aa019c04d8520f7_7b95a3cb6cbcf455_9': 'CONTINUAR',
    'tex1_512x448_4303351e84e4b10d_14': (
        'Em janeiro de 1993, o acordo START-2 foi assinado.\n'
        'Estados Unidos e Russia concordaram em reduzir\n'
        'as ogivas nucleares estrategicas para 3.000 a\n'
        '3.500 em cada pais ate o fim de 2007.'),
}

# Indexes from the reviewed Disc 1 contact sheets. These are menus and HUD
# labels with a transparent text layer, so regenerating the layer keeps the
# original artwork and game layout intact.
BY_INDEX = {
    1:'CONTINUAR\nSAIR', 3:'VAZIO', 4:'CONGELADO', 9:'CONTINUAR',
    10:'FIM DE JOGO', 17:'FACIL\nNORMAL', 18:'SAIR', 19:'EXTREMO',
    20:'DIFICIL\nMUITO DIFICIL', 21:'CARREGAR JOGO', 24:'NOVO ARQUIVO',
    25:'NORMAL\nDIFICIL', 26:'PAGINA', 28:'MUITO FACIL\nFACIL',
    29:'SALVAR JOGO', 30:'MODO', 31:'CARTAO DE MEMORIA', 33:'FOTO',
    34:'SALVAR FOTO', 36:'ENTRADA A', 37:'ENTRADA B', 38:'ZOOM',
    43:'ALERTA', 44:'RADAR: INDISPONIVEL', 47:'EVASAO', 48:'NORMAL',
    49:'RADAR: NORMAL', 81:'ARSENAL', 82:'ARSENAL SUL',
    86:'TENTAR NOVAMENTE', 88:'CODIGO FINAL', 90:'FACIL\nNORMAL\nDIFICIL\nMUITO DIFICIL\nEXTREMO',
    91:'PERSONAGENS', 94:'/CONCLUSOES', 95:'TEMPO TOTAL', 97:'PRONTO\nLUTE!',
    98:'HANGAR DE TANQUES', 99:'DESFILADEIRO', 100:'PREDIO NUCLEAR - TERREO',
    106:'PREDIO NUCLEAR - SUBSOLO 2', 109:'PREDIO NUCLEAR - SUBSOLO 1',
    110:'SALA DO COMANDANTE', 111:'CAVERNAS', 114:'PASSAGEM SUBTERRANEA',
    115:'ENFERMARIA', 116:'TORRE DE COMUNICACOES A', 121:'TORRE DE COMUNICACOES B',
    122:'TOPO DA TORRE', 123:'CAMPO NEVADO', 126:'FORNALHA', 128:'ELEVADOR DE CARGA',
    129:'ARMAZEM', 130:'ARMAZEM NORTE', 132:'BASE SUBTERRANEA',
    133:'ROTA DE SUPRIMENTOS', 134:'ROTA DE FUGA', 136:'ALERTA',
    138:'CODIGO FINAL', 141:'NOME DO CODIGO', 142:'TEMPO', 143:'RACOES',
    145:'SALVAR?', 146:'PONTUACAO', 147:'ITENS ESPECIAIS', 148:'VEZES',
    151:'CELAS', 225:'ERRO', 226:'EXIGENCIA DOS TERRORISTAS',
    229:'SAIR', 230:'UNIDADE FOXHOUND', 232:'REFENS',
    236:'ARQUIVO 00\nDESCRICAO DA MISSAO', 237:'ARMAS NUCLEARES',
    238:'ARQUIVO 02\nEQUIPE DA OPERACAO', 239:'ARQUIVO 01\nRESUMO DA OPERACAO',
    243:'FORCAS ESPECIAIS\nDE NOVA GERACAO', 244:'EQUIPE DE APOIO',
    246:'LIMITE DE TEMPO', 252:'APERTE START', 254:'GALERIA DE CENAS',
    255:'DIARIO DA MISSAO', 256:'OPERACOES ANTERIORES', 258:'SAIR',
    259:'EXTREMO', 260:'DIFICIL\nMUITO DIFICIL', 261:'NOME',
    265:'ALBUM DE FOTOS', 267:'INSTRUCOES', 269:'CONDICAO DE FIM DE JOGO',
    270:'FIM DE JOGO AO SER VISTO', 271:'SELECIONE A DIFICULDADE',
    272:'INICIAR JOGO', 274:'NOVO JOGO', 277:'CONTINUAR AO SER VISTO',
    278:'OPCOES', 279:'SELECIONE O RADAR', 280:'RADAR TIPO 1',
    281:'RADAR TIPO 2', 282:'TIPO DE RADAR', 283:'TIPO 2',
    285:'VISAO EM PRIMEIRA PESSOA', 288:'SEGURAR', 289:'JANELA DE ITENS',
    290:'ANTERIOR', 291:'INVERTER', 292:'VIBRACAO', 293:'BRILHO DA TELA',
    294:'ROLAR', 295:'AJUSTE', 297:'LEGENDAS', 298:'ALTERNAR',
    307:'PERSONAGENS', 308:'TEMPO DE CONCLUSAO', 309:'DIFICIL',
    313:'Analise seus resultados para aprender\ncomo sobreviver no campo de batalha.',
    314:'TEMPO TOTAL'
}
# More reviewed gameplay labels, briefing pages and ending screens. Names of
# people, weapons and companies are deliberately retained where they are names.
BY_INDEX.update({
    0:'CAIXA DE\nPAPELAO', 2:'CURTO', 8:'L1 SOBRESCREVER R1',
    11:'ESPACO DO MAPA', 12:'COORDENADA DE FREQUENCIA', 13:'TESTE',
    15:'BOTAO A =', 16:'BOTAO B =', 22:'CARTAO DE MEMORIA\nENTRADA A',
    23:'CARTAO DE MEMORIA\nENTRADA B', 35:'SETAS = ROLAR',
    39:'ALVO NAO TRAVADO', 40:'MODO', 45:'DOCA DE CARGA', 46:'HELIPORTO',
    52:'M9\nMUNICAO', 53:'SENSOR AP', 54:'RACAO', 55:'GRANADA CHAFF',
    56:'GRANADA ATORDOANTE', 59:'DESIGN DE PERSONAGENS\nE MECANICO\nYOJI SHINKAWA',
    60:'SUPERVISAO DE PERSONAGENS\nHIDEKI SASAKI',
    61:'ARTISTA-CHEFE DE\nPERSONAGENS\nSCOTT DERBY',
    62:'SUPERVISAO DE CENARIOS\nYUTAKA NEGISHI',
    63:'ARTISTAS-CHEFES DE CENARIOS\nKEVIN GORDON\nRYAN ANDREWS',
    64:'DIRECAO DE ANIMACAO\nSO TOYOTA\nMASAHIRO YOSHINAGA',
    65:'SUPERVISAO DE PROGRAMACAO\nKAZUNOBU UEHARA',
    66:'PROGRAMADOR-CHEFE\nRICH BARNES', 67:'DIRETOR DE TECNOLOGIA\nJAMES O REILLY',
    68:'LIDER DE PROJETO\nCAREY MURRAY',
    69:'PROGRAMADOR DE FERRAMENTAS\nKENICHIRO KANO',
    70:'DIRETOR DE SOM\nSTEVE HENIFIN', 71:'CONSULTOR TECNICO\nTED TRAVER',
    72:'SUPERVISOR DE SOM\nKAZUKI MURAOKA',
    73:'MUSICA DE\nNORIHIKO HIBINO\nSTEVE HENIFIN',
    74:'DESIGNERS-CHEFES\nTODD MACINTYRE\nBRAD FURMINGER',
    75:'ROTEIRO DE\nHIDEO KOJIMA\nTOMOKAZU FUKUSHIMA',
    76:'CONSULTOR MILITAR\nMOTOSADA MORI',
    77:'COORDENADOR DE ACAO\nDAS CENAS\nMITSUO ABE',
    78:'GERENTES ASSOCIADOS\nDE PRODUCAO\nSHIRO MUKAIDE\nSHINJI YAMASHITA',
    79:'SUPERVISOR DE DESENVOLVIMENTO\nTAKASHI MIZUTANI',
    83:'NOME DO NIVEL', 84:'CUIDADO', 85:'SOCOM\nMUNICAO',
    87:'ENVIE SEU CODIGO PARA', 101:'FAMAS\nMUNICAO', 102:'PSG1-T\nMUNICAO',
    103:'PSG1\nMUNICAO', 105:'GRANADA DE MAO', 112:'FA-MAS\nARMA MILITAR FRANCESA\nUSE COM CUIDADO',
    118:'PENTAZEMINA', 120:'PRECISAO', 138:'CODIGO FINAL',
    149:'APENAS PESSOAL\nAUTORIZADO', 152:'DETECTOR DE MINAS',
    153:'VISOR\nTERMICO', 154:'SOCOM\nSILENCIADOR', 156:'GRANADA',
    160:'CAMERA\nDIGITAL', 163:'REMEDIO P/\nRESFRIADO',
    165:'COLETE\nBALISTICO', 166:'MASCARA DE GAS', 167:'VISOR\nNOTURNO',
    192:'UM JOGO DE\nHIDEO KOJIMA', 193:'ALASCA - MAR DE BERING',
    194:'KONAMI COMPUTER ENTERTAINMENT JAPAN\nAPRESENTA',
    196:'SUBMARINO NUCLEAR DISCOVERY\nCLASSE OHIO',
    200:'DIRECAO DE ARTE\nYOJI SHINKAWA', 201:'COPRODUTOR\nDENIS DYACK',
    202:'COLABORACAO\nNINTENDO CO., LTD.', 203:'DESENVOLVIDO POR\nSILICON KNIGHTS, INC.',
    204:'DIRIGIDO POR\nYOSHIKAZU MATSUHANA\nTAKASHI MIZUTANI',
    205:'PRODUTOR EXECUTIVO\nMOTOYUKI YOSHIOKA',
    206:'DESIGN E SUPERVISAO EXECUTIVA\nHIDEO KOJIMA',
    207:'PRODUZIDO POR\nHIDEO KOJIMA\nYOSHIKAZU MATSUHANA',
    208:'PRODUCAO\nDIREITOS AUTORAIS', 209:'PUBLICADORA\nKONAMI CORPORATION',
    210:'DIRECAO DE CENAS EM TEMPO REAL\nRYUHEI KITAMURA',
    220:'PENTAZEMINA', 221:'PENTAZEMINA', 227:'ARQUIVO 03\nINFORMACOES DETALHADAS',
    228:'DRA. NAOMI', 231:'APRIMORAMENTO GENETICO',
    233:'METODO DE INFILTRACAO', 240:'RESPONSAVEL PELA OPERACAO',
    241:'MOTIVO DA APROVACAO\nUNANIME', 245:'ARMAMENTO DOS TERRORISTAS',
    249:'ARQUIVO 01\nRESUMO DA OPERACAO',
    250:'Ajuste o brilho do monitor\nate a escala cinza abaixo\nda linha azul desaparecer.',
    253:'LICENCIADO PELA NINTENDO', 257:'SANGUE',
    262:'DIGITE O NOME', 266:'MUITO FACIL\nFACIL',
    268:'FACIL\nNORMAL', 273:'DIFICIL\nMUITO DIFICIL',
    276:'NORMAL\nDIFICIL', 284:'MUITO FACIL\nFACIL',
    287:'FRANCES', 296:'ESTEREO', 299:'COR', 300:'COR',
    301:'TROCA DE TRAJE', 302:'EXORCIZAR', 303:'EXORCIZAR',
    315:'CAPITULO MERYL', 316:'CAPITULO OTACON'
})
items = json.loads((R / 'texture-contact-index.json').read_text())
for index, value in BY_INDEX.items():
    TEXT[items[index][0]] = value

FONT = '/usr/share/fonts/liberation/LiberationSans-Regular.ttf'
for stem, text in TEXT.items():
    base = Image.open(SRC / (stem + '.png')).convert('RGBA')
    im = Image.new('RGBA', base.size, (0, 0, 0, 0))
    draw = ImageDraw.Draw(im)
    lines = text.splitlines()
    # Start large, then ensure even the Portuguese label fits its original slot.
    size = max(6, int(base.height / max(1.4, len(lines) * 1.25)))
    while size > 5:
        font = ImageFont.truetype(FONT, size)
        widths = [draw.textbbox((0, 0), line, font=font)[2] for line in lines]
        if max(widths) <= base.width - 2:
            break
        size -= 1
    font = ImageFont.truetype(FONT, size)
    total = sum(draw.textbbox((0, 0), line, font=font)[3] for line in lines)
    y = max(0, (base.height - total) // 2)
    for line in lines:
        box = draw.textbbox((0, 0), line, font=font)
        draw.text(((base.width - box[2]) // 2, y - box[1]), line, font=font, fill=(220, 220, 220, 255), stroke_width=0)
        y += box[3]
    im.save(OUT / (stem + '.png'))

# The title mark itself is artwork, but its small English tagline is a text
# layer. Keep the mark and replace just that strip.
title_stem = 'tex1_402x104_87393700c268f1cb_92a6a519590013fb_9'
title = Image.open(SRC / (title_stem + '.png')).convert('RGBA')
alpha = title.getchannel('A')
ImageDraw.Draw(alpha).rectangle((0, 0, title.width, 13), fill=0)
title.putalpha(alpha)
draw = ImageDraw.Draw(title)
font = ImageFont.truetype(FONT, 8)
label = 'ACAO DE ESPIONAGEM TATICA'
box = draw.textbbox((0, 0), label, font=font)
draw.text(((title.width - box[2]) // 2, 1), label, font=font, fill=(200, 200, 200, 255))
title.save(OUT / (title_stem + '.png'))
print('title textures:', len(TEXT), OUT)
