"""Build the Grupo Mozzer pedagogical-support gallery from the catalog PDF pages.

Pages are rendered raster images in .pdf-research/moz-pages. Each product block
is cropped below its description and above its spec strip, trimmed on white,
fitted into a 900x900 tile and saved as WebP.
Output: images/mozzer/*.webp + .references/mozzer-gallery.json.
"""
import json
import re
import subprocess
import unicodedata
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

ROOT = Path('/opt/dgvibe-data/projects/site-como-catalogo-kam9')
SRC = ROOT / '.pdf-research' / 'moz-pages'
OUT = ROOT / 'images' / 'mozzer'
OUT.mkdir(parents=True, exist_ok=True)

BARS = json.loads((ROOT / '.pdf-research' / 'moz-bars.json').read_text())

# default full-frame crop for single-product pages (title/desc above, spec strip below)
FULL = (70, 180, 1820, 1225)
# custom crops / slots: (group, name, page, layout)
PRODUCTS = [
    # ---------------- Educativos e Alfabetização ----------------
    ('educativos', 'Painel Meu 1º Mapa do Mundo', 4, 'LT'),
    ('educativos', 'Q.C. Mapa-Múndi Gigante', 4, 'RT'),
    ('educativos', 'Q.C. Biomas do Brasil', 4, 'LB'),
    ('educativos', 'Alfabeto Centopeia', 5, 'L'),
    ('educativos', 'Tabuleiro Matemático · Tabuada de 1 a 10', 5, 'R'),
    ('educativos', 'Q.C. Alfabeto em Libras', 6, 'L'),
    ('educativos', 'Q.C. Números em Libras', 6, 'RT'),
    ('educativos', 'Q.C. Números Animados', 6, 'RB'),
    ('educativos', 'Partes do Corpo Humano', 7, 'L'),
    ('educativos', 'Sistemas do Corpo Humano', 7, 'R'),
    ('educativos', 'Brincando de Vestir', 8, (70, 158, 1820, 1225)),
    ('educativos', 'Relógio Didático', 9, 'L'),
    ('educativos', 'Painel do Sistema Solar', 9, 'R'),
    ('educativos', 'Q.C. Famílias & Filhotes', 11, 'L'),
    ('educativos', 'Alinhavos Natureza', 11, 'R'),
    ('educativos', 'Q.C. Mapa do Brasil', 13, FULL),
    ('educativos', 'Stencil Aprendendo Escrever', 14, 'L'),
    ('educativos', 'Stencil Aprendendo Desenhar', 14, 'R'),
    ('educativos', 'Stencil Réguas Montessori', 15, 'L'),
    ('educativos', 'Q.C. Alfabeto Animado', 15, 'R'),
    ('educativos', 'Descobrindo Sílabas', 16, FULL),
    ('educativos', 'Descobrindo Números', 17, 'L'),
    ('educativos', 'Descobrindo Matemática', 17, 'RT'),
    ('educativos', 'Descobrindo Profissões', 17, 'RB'),
    ('educativos', 'Conhecendo os Animais · Onde Vivem', 18, 'LT'),
    ('educativos', 'Conhecendo os Animais · O Que Comem', 18, 'LB'),
    ('educativos', 'Conhecendo os Animais · Pais e Filhotes', 18, 'R'),
    ('educativos', 'Q.C. Sombras dos Bichos', 19, 'L'),
    ('educativos', 'Q.C. Jogo dos Opostos', 19, 'R'),
    ('educativos', 'Q.C. Cores & Associações', 20, 'L'),
    ('educativos', 'Q.C. Conta & Monta Números', 20, 'R'),
    ('educativos', 'Q.C. Brinca & Monta Vogais', 21, FULL),
    ('educativos', 'Kit Colorir e Brincar · Animais', 22, 'L'),
    ('educativos', 'Kit Colorir e Brincar · Dinos', 22, 'RT'),
    ('educativos', 'Kit Colorir e Brincar · Meios de Transporte', 22, 'RB'),
    ('educativos', 'Quebra-Cabeça Soletrar · Sítio', 23, 'L'),
    ('educativos', 'Quebra-Cabeça Soletrar · Bichinhos', 23, 'RT'),
    ('educativos', 'Quebra-Cabeça Soletrar · Frutas', 23, 'RB'),
    ('educativos', 'Letras · 40 peças', 24, 'L'),
    ('educativos', 'Letras · 80 peças', 24, 'RT'),
    ('educativos', 'Letras · 160 peças', 24, 'RB'),
    ('educativos', 'Letras e Números · 80 peças', 25, 'LT'),
    ('educativos', 'Bingo Letras', 25, 'R'),
    ('educativos', 'Números · 40 peças', 25, 'LB'),

    # ---------------- Escolares, Louças e Quadros ----------------
    ('escolares', 'Lousa Risque e Rabisque · Branca de Neve', 26, 'LT'),
    ('escolares', 'Lousa Risque e Rabisque · Os Três Porquinhos', 26, 'LB'),
    ('escolares', 'Lousa Risque e Rabisque · Dinossauros', 26, 'R'),
    ('escolares', 'Kit de Pintura · Branca de Neve', 27, 'L'),
    ('escolares', 'Kit de Pintura · A Pequena Sereia', 27, 'RT'),
    ('escolares', 'Kit de Pintura · Dinos', 27, 'RB'),
    ('escolares', 'Apagador Simples', 28, (84, 250, 303, 445)),
    ('escolares', 'Apagador para Quadro', 28, (305, 245, 590, 445)),
    ('escolares', 'Apagador para Quadro com Porta Giz', 28, (610, 219, 912, 462)),
    ('escolares', 'Cavalete Tripé para Quadros', 28, (70, 748, 935, 1195)),
    ('escolares', 'Quadro Verde', 28, (940, 220, 1820, 972)),
    ('escolares', 'Quadro Branco', 29, (72, 215, 946, 965)),
    ('escolares', 'Quadro Negro (fora de linha)', 29, (956, 215, 1820, 965)),

    # ---------------- Jogos de Tabuleiro e Cartas ----------------
    ('tabuleiros', 'Rummi Game', 30, FULL),
    ('tabuleiros', 'Cruza Palavras 2 em 1', 31, (70, 155, 946, 1230)),
    ('tabuleiros', 'Cruzadinha (fora de linha)', 31, 'RT'),
    ('tabuleiros', 'Crosswords', 31, 'RB'),
    ('tabuleiros', 'Jogo Xadrez e Damas Escolar', 32, 'LT'),
    ('tabuleiros', 'Xadrez Oficial', 32, 'R'),
    ('tabuleiros', 'Jogo Xadrez Escolar', 32, 'LB'),
    ('tabuleiros', 'Jogo da Trilha · Sacola', 33, 'LT'),
    ('tabuleiros', 'Jogo de Ludo · Sacola', 33, 'RT'),
    ('tabuleiros', 'Jogo de Damas · Sacola', 33, 'LB'),
    ('tabuleiros', 'Jogo de Xadrez · Sacola', 33, 'RB'),
    ('tabuleiros', 'Jogo 6 em 1', 34, (70, 185, 1820, 1222)),
    ('tabuleiros', 'Jogo de Damas e Trilha', 35, 'LT'),
    ('tabuleiros', 'Jogo de Damas e Ludo', 35, 'RT'),
    ('tabuleiros', 'Jogo 3 em 1 (fora de linha)', 35, 'RB'),
    ('tabuleiros', 'Jogo 4 em 1', 35, 'LB'),

    # ---------------- Jogos de Construção e Estratégia ----------------
    ('construcao', 'Pega Varetas', 36, 'LT'),
    ('construcao', 'Tangram Colors', 36, 'R'),
    ('construcao', 'Tangram Desafio', 36, 'LB'),
    ('construcao', 'Blocos Coloridos · 40 peças', 37, (1495, 160, 1812, 420)),
    ('construcao', 'Blocos Coloridos · 70 peças', 37, (1450, 445, 1800, 742)),
    ('construcao', 'Blocos Coloridos · 100 peças', 37, (1410, 785, 1812, 1160)),
    ('construcao', 'Plaquetas Desafio', 38, 'L'),
    ('construcao', 'Plaquetas Colors', 38, 'R'),
    ('construcao', 'Plaquetas de Montar · 40 peças', 39, (80, 200, 400, 470)),
    ('construcao', 'Plaquetas de Montar · 80 peças', 39, (90, 480, 440, 765)),
    ('construcao', 'Plaquetas de Montar · 120 peças', 39, (85, 790, 465, 1160)),
    ('construcao', 'Construtor · 40 peças', 40, (85, 190, 425, 440)),
    ('construcao', 'Construtor · 80 peças', 40, (80, 455, 455, 765)),
    ('construcao', 'Construtor · 120 peças', 40, (75, 780, 510, 1170)),
    ('construcao', 'Construtor Colorir e Brincar', 41, FULL),
    ('construcao', 'Torre Lúdica · Animais', 42, 'L'),
    ('construcao', 'Torre Lúdica · Clássica', 42, 'R'),
    ('construcao', 'Castelo das Fadas', 43, 'L'),
    ('construcao', 'Castelo do Príncipe', 43, 'R'),
    ('construcao', 'Torre Equilíbrio Clássica · 54 peças', 44, 'L'),
    ('construcao', 'Torre Equilíbrio Cores · 69 peças', 44, 'R'),
    ('construcao', 'Torre Equilíbrio Pro · 54 peças', 45, FULL),

    # ---------------- Lazer e Desenvolvimento ----------------
    ('lazer', 'Balanço Infantil (fora de linha)', 46, 'LT'),
    ('lazer', 'Balanço Grande', 46, 'LB'),
    ('lazer', 'Balanço Cavalinho', 46, 'R'),
    ('lazer', 'Balanço Bebê · Rosa', 47, 'L'),
    ('lazer', 'Balanço Bebê · Vermelho (fora de linha)', 47, 'R'),

    # ---------------- Esportes e Recreativos ----------------
    ('esportes', 'Jogo Gol a Gol', 48, (70, 142, 940, 638)),
    ('esportes', 'Jogo Dedobol / Peleteco', 48, (952, 184, 1820, 632)),
    ('esportes', 'Jogo de Botão · Solapa com 1 Time', 48, (72, 864, 946, 1218)),
    ('esportes', 'Jogo de Botão · Caixa com 2 Times', 48, (956, 864, 1820, 1218)),
    ('esportes', 'Campo Futebol de Botão · 40 × 60 cm', 49, (712, 140, 1674, 480)),
    ('esportes', 'Campo Futebol de Botão · 60 × 90 cm', 49, (298, 720, 1740, 1212)),
    ('esportes', 'Tabela de Basquete', 50, (72, 190, 946, 1185)),
    ('esportes', 'Tabela de Basquete · Free Style', 50, (1140, 212, 1820, 1190)),
    ('esportes', 'Kit Ping-Pong', 51, (70, 170, 940, 625)),
    ('esportes', 'Jogo Ping-Pong', 51, (950, 170, 1820, 625)),
    ('esportes', 'Kit de Tacos / Bets · Sport Time', 52, 'L'),
    ('esportes', 'Raquete de Beach Tennis (fora de linha)', 52, 'RT'),
    ('esportes', 'Jogo de Frescobol · Sport Time', 52, 'RB'),

    # ---------------- Dominós e Memórias ----------------
    ('dominos', 'Dominó Tradicional · Plástico (estojo)', 53, 'L'),
    ('dominos', 'Dominó Tradicional · Madeira (estojo)', 53, 'R'),
    ('dominos', 'Dominó Desenho e Escrita', 54, 'G1T'),
    ('dominos', 'Dominó Animais', 54, 'G2T'),
    ('dominos', 'Dominó Animais · Em Inglês', 54, 'G3T'),
    ('dominos', 'Dominó Dinos', 54, 'G1B'),
    ('dominos', 'Dominó Alfabeto A ao Z', 54, 'G2B'),
    ('dominos', 'Dominó Frutas e Cores', 54, 'G3B'),
    ('dominos', 'Dominó Desenho e Escrita (estojo)', 55, 'G1T'),
    ('dominos', 'Dominó Animais (estojo)', 55, 'G2T'),
    ('dominos', 'Dominó Animais · Em Inglês (estojo)', 55, 'G3T'),
    ('dominos', 'Dominó Dinos (estojo)', 55, 'G1B'),
    ('dominos', 'Dominó Alfabeto A ao Z (estojo)', 55, 'G2B'),
    ('dominos', 'Dominó Frutas e Cores (estojo)', 55, 'G3B'),
    ('dominos', 'Memória Baby · Cores e Emoções', 56, 'L'),
    ('dominos', 'Memória Baby · Carinhas de Animais', 56, 'RT'),
    ('dominos', 'Memória Baby · Natureza Encantada', 56, 'RB'),
    ('dominos', 'Memória em Blocos · Baby Farm', 57, 'L'),
    ('dominos', 'Memória em Blocos · Baby Pets', 57, 'RT'),
    ('dominos', 'Memória em Blocos · Baby Zoo', 57, 'RB'),
    ('dominos', 'Memória Dinos', 58, 'G1T'),
    ('dominos', 'Memória Cores · Trilíngue', 58, 'G2T'),
    ('dominos', 'Memória Animais · Trilíngue', 58, 'G3T'),
    ('dominos', 'Memória Animais', 58, 'G1B'),
    ('dominos', 'Memória Fazendinha', 58, 'G2B'),
    ('dominos', 'Memória Frutas', 58, 'G3B'),
    ('dominos', 'Memória Dinos (estojo)', 59, 'G1T'),
    ('dominos', 'Memória Cores · Trilíngue (estojo)', 59, 'G2T'),
    ('dominos', 'Memória Animais · Em Inglês (estojo)', 59, 'G3T'),
    ('dominos', 'Memória Animais (estojo)', 59, 'G1B'),
    ('dominos', 'Memória Fazendinha (estojo)', 59, 'G2B'),
    ('dominos', 'Memória Frutas (estojo)', 59, 'G3B'),

    # ---------------- Quebra-Cabeças ----------------
    ('quebra-cabecas', 'Meu 1º Quebra-Cabeça', 60, 'L'),
    ('quebra-cabecas', 'Q.C. Animais & Sons da Fazenda', 60, 'R'),
    ('quebra-cabecas', 'Q.C. Monta Bichos', 61, FULL),
    ('quebra-cabecas', 'Q.C. Dinos', 62, 'G1T'),
    ('quebra-cabecas', 'Q.C. Cuidando da Natureza', 62, 'G2T'),
    ('quebra-cabecas', 'Q.C. Estações do Ano', 62, 'G3T'),
    ('quebra-cabecas', 'Q.C. Cinderela', 62, 'G1B'),
    ('quebra-cabecas', 'Q.C. Branca de Neve', 62, 'G2B'),
    ('quebra-cabecas', 'Q.C. Os Três Porquinhos', 62, 'G3B'),
    ('quebra-cabecas', 'Q.C. Dinos (estojo)', 63, 'G1T'),
    ('quebra-cabecas', 'Q.C. Cuidando da Natureza (estojo)', 63, 'G2T'),
    ('quebra-cabecas', 'Q.C. Estações do Ano (estojo)', 63, 'G3T'),
    ('quebra-cabecas', 'Q.C. Cinderela (estojo)', 63, 'G1B'),
    ('quebra-cabecas', 'Q.C. Branca de Neve (estojo)', 63, 'G2B'),
    ('quebra-cabecas', 'Q.C. Os Três Porquinhos (estojo)', 63, 'G3B'),
    ('quebra-cabecas', 'Q.C. em Blocos · Fazenda', 64, FULL),
    ('quebra-cabecas', 'Quebra-Cabeça em Blocos · Fundo do Mar', 65, (70, 161, 946, 1216)),
    ('quebra-cabecas', 'Quebra-Cabeça em Blocos · Dinos', 65, 'RT'),
    ('quebra-cabecas', 'Quebra-Cabeça em Blocos · Pets', 65, 'RB'),

    # ---------------- Faz de Conta e Casinhas ----------------
    ('faz-de-conta', 'Casinha de Bonecas · Sweet Home', 66, (70, 70, 1820, 1225)),
    ('faz-de-conta', 'Casinha · Yellow House', 67, FULL),
    ('faz-de-conta', 'Fogão Super Chef · Rosa', 68, 'L'),
    ('faz-de-conta', 'Geladeira Super Lux · Rosa', 68, 'R'),
    ('faz-de-conta', 'Geladeira Super Lux · Vermelha (fora de linha)', 69, (1490, 50, 1820, 490)),
    ('faz-de-conta', 'Pia Super Clean · Vermelha (fora de linha)', 69, (1495, 490, 1825, 900)),
    ('faz-de-conta', 'Fogão Super Chef · Vermelho (fora de linha)', 69, (1490, 895, 1825, 1225)),

    # ---------------- Playsets e Carrinhos ----------------
    ('playsets', 'Car Service · Postinho e Garagem', 70, FULL),
    ('playsets', 'Painel Expositor · 20 Carrinhos', 71, 'L'),
    ('playsets', 'Painel Expositor · 35 Carrinhos', 71, 'R'),
    ('playsets', 'Fazendinha · Mix (Caixa Mista)', 72, (70, 344, 1820, 1195)),
    ('playsets', 'Fazendinha · Celeiro', 73, (70, 144, 946, 710)),
    ('playsets', 'Fazendinha · Casa e Moinho', 73, 'RT'),
    ('playsets', 'Fazendinha · Estábulo', 73, 'RB'),
    ('playsets', 'Playset · Sítio Feliz', 74, (70, 95, 946, 630)),
    ('playsets', 'Playset · Zoo', 74, (70, 708, 946, 1232)),
    ('playsets', 'Playset · Dinos Park', 75, (70, 80, 946, 590)),
    ('playsets', 'Playset · Reino Animal', 75, (70, 670, 946, 1232)),
    ('playsets', 'Casinha Didática', 76, 'L'),
    ('playsets', 'Super Cubo Didático', 76, 'R'),

    # ---------------- Primeira Infância e Musical ----------------
    ('primeira-infancia', 'Cubo Didático · Mix (Caixa Mista)', 77, (72, 193, 946, 562)),
    ('primeira-infancia', 'Cubo Didático · Formas Geométricas', 77, (956, 200, 1820, 596)),
    ('primeira-infancia', 'Cubo Didático · Letras', 77, (70, 790, 946, 1216)),
    ('primeira-infancia', 'Cubo Didático · Números', 77, (956, 790, 1820, 1216)),
    ('primeira-infancia', 'Animais Didáticos · Mix (Caixa Mista) (fora de linha)', 78, 'L'),
    ('primeira-infancia', 'Animais Didáticos · Elefante', 78, 'RT'),
    ('primeira-infancia', 'Animais Didáticos · Cão (fora de linha)', 78, 'RB'),
    ('primeira-infancia', 'Animais Didáticos · Tartaruga', 79, 'LT'),
    ('primeira-infancia', 'Animais Didáticos · Girafa', 79, 'RT'),
    ('primeira-infancia', 'Animais Didáticos · Dino (fora de linha)', 79, 'LB'),
    ('primeira-infancia', 'Animais Didáticos · Porquinho', 79, 'RB'),
    ('primeira-infancia', 'Xilofone Infantil', 80, 'LT'),
    ('primeira-infancia', 'Xilofone Little Cat', 80, (956, 184, 1820, 1208)),
    ('primeira-infancia', 'Xilofone Little Lion', 80, 'LB'),
    ('primeira-infancia', 'Mesinha Didática 2 em 1', 81, (70, 180, 1820, 1204)),

    # ---------------- Móveis Infantis e Montessori ----------------
    ('moveis', 'Cavalinho Gangorra Montessori', 10, FULL),
    ('moveis', 'Escorregador Montessori', 82, FULL),
    ('moveis', 'Conjunto Mesa e Cadeira Cubo Montessori', 86, FULL),
    ('moveis', 'Gangorra Pikler', 84, FULL),
    ('moveis', 'Torre de Aprendizagem Montessori', 85, FULL),
    ('moveis', 'Régua de Crescimento · Girafa', 83, (70, 122, 946, 1230)),
    ('moveis', 'Régua de Crescimento · Dino', 83, 'R'),
    ('moveis', 'Cadeira Cubo Montessori', 87, 'L'),
    ('moveis', 'Escadinha Montessori', 87, 'R'),
]

GROUPS = [
    ('educativos', 'Educativos e Alfabetização'),
    ('escolares', 'Escolares, Louças e Quadros'),
    ('tabuleiros', 'Jogos de Tabuleiro e Cartas'),
    ('construcao', 'Jogos de Construção e Estratégia'),
    ('lazer', 'Lazer e Desenvolvimento'),
    ('esportes', 'Esportes e Recreativos'),
    ('dominos', 'Dominós e Memórias'),
    ('quebra-cabecas', 'Quebra-Cabeças'),
    ('faz-de-conta', 'Faz de Conta e Casinhas'),
    ('playsets', 'Playsets e Carrinhos'),
    ('primeira-infancia', 'Primeira Infância e Musical'),
    ('moveis', 'Móveis Infantis e Montessori'),
]

GRID_COLS = ((70, 640), (655, 1220), (1245, 1820))
GRID_ROWS = {
    54: {'T': (130, 582), 'B': (742, 1212)},
    58: {'T': (130, 582), 'B': (743, 1216)},
    62: {'T': (103, 582), 'B': (780, 1175)},
    55: {'T': (130, 582), 'B': (742, 1212)},
    59: {'T': (130, 582), 'B': (743, 1216)},
    63: {'T': (103, 582), 'B': (780, 1175)},
}
COL = {'L': (72, 946), 'R': (956, 1820)}
BOTTOM_OVERRIDE = {79: {'L': 684}}


def bottom_bar(page, side):
    if side in BOTTOM_OVERRIDE.get(page, {}):
        return BOTTOM_OVERRIDE[page][side]
    cands = []
    for b in BARS.get('p%03d' % page, []):
        if b['y'] < 400 or b['w'] < 450:
            continue
        if (side == 'L' and b['x'] < 500) or (side == 'R' and b['x'] > 900):
            cands.append(b['y'])
    return min(cands) if cands else None


def slot_rect(page, slot):
    if slot in ('L', 'R'):
        x0, x1 = COL[slot]
        return (x0, 198, x1, 1218)
    col = slot[0]
    pos = slot[1:]
    x0, x1 = COL[col]
    by = bottom_bar(page, col)
    if pos == 'T':
        y1 = (by - 72) if by else 1218
        return (x0, 198, x1, y1)
    if pos == 'B':
        y0 = (by + 136) if by else 820
        return (x0, y0, x1, 1218)
    return (x0, 198, x1, 1218)


def grid_rect(page, slot):
    ci = int(slot[1]) - 1
    row = slot[2]
    x0, x1 = GRID_COLS[ci]
    y0, y1 = GRID_ROWS[page][row]
    return (x0, y0, x1, y1)


MASKS = {
    'Cavalete Tripé para Quadros': [(70, 745, 760, 842)],
    'Brincando de Vestir': [(1190, 150, 1530, 230)],
    'Conhecendo os Animais · Onde Vivem': [(72, 100, 946, 128), (450, 128, 946, 156), (560, 156, 946, 186)],
    'Conhecendo os Animais · O Que Comem': [(250, 760, 946, 788), (600, 788, 946, 816)],
    'Quebra-Cabeça Soletrar · Bichinhos': [(1320, 128, 1826, 188)],
    'Quebra-Cabeça Soletrar · Frutas': [(1360, 760, 1826, 784), (1450, 786, 1826, 818)],
    'Lousa Risque e Rabisque · Dinossauros': [(956, 95, 1525, 220)],
    'Cruza Palavras 2 em 1': [(60, 150, 806, 214)],
    'Jogo 6 em 1': [(60, 185, 1010, 278), (60, 300, 700, 390)],
    'Plaquetas Desafio': [(72, 100, 680, 185)],
    'Plaquetas Colors': [(956, 100, 1450, 184)],
    'Torre Lúdica · Animais': [(72, 100, 946, 127), (72, 127, 600, 149), (72, 151, 450, 178)],
    'Torre Lúdica · Clássica': [(956, 100, 1826, 127), (956, 127, 1320, 150)],
    'Quebra-Cabeça em Blocos · Fundo do Mar': [(60, 158, 516, 228)],
    'Casinha de Bonecas · Sweet Home': [(90, 66, 932, 96), (100, 104, 934, 131), (98, 131, 662, 161), (98, 161, 425, 192)],
    'Cubo Didático · Formas Geométricas': [(950, 158, 1340, 190)],
    'Cubo Didático · Letras': [(60, 788, 480, 822)],
    'Cubo Didático · Números': [(950, 788, 1320, 822)],
    'Xilofone Little Cat': [(950, 182, 1360, 216)],
    'Mesinha Didática 2 em 1': [(60, 180, 900, 222)],
    'Régua de Crescimento · Girafa': [(70, 122, 620, 152), (70, 152, 645, 180), (70, 180, 530, 210)],
    'Tabela de Basquete · Free Style': [(1060, 880, 1310, 950)],
}

_CACHE = {}


def rowstats(page, x0, x1, w=200):
    key = (page, x0, x1)
    if key in _CACHE:
        return _CACHE[key]
    y0, y1 = 60, 1320
    h = y1 - y0
    raw = subprocess.run([
        'convert', str(SRC / ('p%03d.jpg' % page)),
        '-crop', '%dx%d+%d+%d' % (x1 - x0, h, x0, y0), '+repage',
        '-resize', '%dx%d!' % (w, h), '-depth', '8', 'rgb:-'
    ], capture_output=True, check=True).stdout
    out = []
    for yy in range(h):
        base = yy * w * 3
        sat = 0
        dark = 0
        for xx in range(w):
            r = raw[base + xx * 3]
            g = raw[base + xx * 3 + 1]
            bl = raw[base + xx * 3 + 2]
            lum = (r * 299 + g * 587 + bl * 114) // 1000
            if max(r, g, bl) - min(r, g, bl) > 40 and lum < 246:
                sat += 1
            if lum < 180:
                dark += 1
        out.append((sat / w, dark / w))
    _CACHE[key] = out
    return out


def sat_segments(page, x0, x1, y0, y1, satthr=0.012, darkthr=0.12, gap=6):
    rs = rowstats(page, x0, x1)
    active = [y for y in range(y0, y1) if rs[y - 60][0] > satthr or rs[y - 60][1] > darkthr]
    out = []
    for i in active:
        if out and i - out[-1][1] <= gap + 1:
            out[-1][1] = i
        else:
            out.append([i, i])
    return [s for s in out if s[1] - s[0] >= 3]


def auto_rect(page, layout):
    col = layout[0]
    x0, x1 = COL[col]
    if layout in ('L', 'R'):
        ytop, ybot, by = 92, 1230, None
    elif layout[1] == 'T':
        by = bottom_bar(page, col)
        ytop, ybot = 92, (by - 3 if by else 1230)
    else:
        by = bottom_bar(page, col) or 680
        ytop, ybot = by + 44, 1230
    segs = sat_segments(page, x0, x1, ytop, ybot)
    while len(segs) > 1 and segs[0][1] - segs[0][0] <= 38 and segs[0][0] < ytop + 145:
        segs.pop(0)
    if layout[1:] == 'T' and by:
        while len(segs) > 1 and segs[-1][1] - segs[-1][0] <= 55 and segs[-1][0] >= by - 130:
            segs.pop()
    if len(segs) > 1 and segs[-1][1] - segs[-1][0] <= 30:
        gap = segs[-1][0] - segs[-2][1]
        if gap >= 35 and segs[-1][0] >= ybot - 120:
            segs.pop()
    if not segs:
        return (x0, 140, x1, 1220)
    return (x0, max(ytop, segs[0][0] - 4), x1, min(ybot, segs[-1][1] + 4))


def rect_for(page, layout):
    if isinstance(layout, tuple):
        return layout
    if layout == 'FULL':
        return FULL
    if layout.startswith('G'):
        return grid_rect(page, layout)
    return auto_rect(page, layout)


def slugify(name):
    text = unicodedata.normalize('NFKD', name).encode('ascii', 'ignore').decode()
    out = []
    for ch in text.lower():
        if ch.isalnum():
            out.append(ch)
        elif out and out[-1] != '-':
            out.append('-')
    return ''.join(out).strip('-')


def render(item):
    group, name, page, layout = item
    x0, y0, x1, y1 = rect_for(page, layout)
    slug = slugify(name)
    dest = OUT / (slug + '.webp')
    src = SRC / ('p%03d.jpg' % page)
    cmd = [
        'convert', str(src),
        '-crop', '%dx%d+%d+%d' % (x1 - x0, y1 - y0, x0, y0), '+repage',
    ]
    for mx0, my0, mx1, my1 in MASKS.get(name, []):
        cx0, cy0 = max(mx0, x0), max(my0, y0)
        cx1, cy1 = min(mx1, x1), min(my1, y1)
        if cx0 >= cx1 or cy0 >= cy1:
            continue
        cmd += ['-fill', 'white', '-stroke', 'none', '-draw',
                'rectangle %d,%d %d,%d' % (cx0 - x0, cy0 - y0, cx1 - x0, cy1 - y0)]
    cmd += [
        '-bordercolor', 'white', '-border', '16', '-fuzz', '4%', '-trim', '+repage',
        '-filter', 'Lanczos', '-resize', '820x820',
        '-background', 'white', '-gravity', 'center', '-extent', '900x900',
        '-modulate', '100,107,100', '-brightness-contrast', '0x4',
        '-unsharp', '0x0.6+0.5+0.01',
        '-strip', '-quality', '86', str(dest)]
    subprocess.run(cmd, check=True)
    return group, name, page, layout, 'images/mozzer/' + slug + '.webp'


def main():
    for group, name, page, layout in PRODUCTS:
        if isinstance(layout, str) and layout not in ('FULL',) and not layout.startswith('G'):
            auto_rect(page, layout)
    with ThreadPoolExecutor(max_workers=8) as ex:
        results = list(ex.map(render, PRODUCTS))
    manifest = {'groups': []}
    by_group = {}
    for group, name, page, layout, img in results:
        by_group.setdefault(group, []).append(
            {'name': name, 'img': img, 'w': 900, 'h': 900, 'page': page})
    for gkey, label in GROUPS:
        items = by_group.get(gkey, [])
        manifest['groups'].append({'key': gkey, 'name': label, 'items': items})
        print('%s: %d itens' % (label, len(items)))
    target = ROOT / '.references' / 'mozzer-gallery.json'
    target.write_text(json.dumps(manifest, ensure_ascii=False, indent=1))
    print('total:', sum(len(g['items']) for g in manifest['groups']), '->', target)


if __name__ == '__main__':
    main()
