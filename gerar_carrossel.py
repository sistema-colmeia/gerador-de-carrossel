#!/usr/bin/env python3
"""
gerar_carrossel.py — Gerador de carrossel pro Instagram (1080x1350)
com Python + Pillow. Fundo com degradê + hexágonos, tipografia forte,
numeração, barra de progresso e folha de contato no fim.

COMO USAR:
  1. Edite a seção CONFIG (sua marca) e a lista SLIDES (seu conteúdo).
  2. Rode:  python3 gerar_carrossel.py
  3. Os slides saem em ./saida/slide-01.jpg ... + contato.jpg (folha
     com todos os slides lado a lado, pra conferir o conjunto).

Dependência: Pillow (pip install pillow) e uma fonte sans forte
(o padrão procura Noto Sans; ajuste FONT_DIR se precisar).

Nasceu de carrosséis reais publicados: o motor (fundo, quebra de
texto, slide, rodapé) é o mesmo da produção; o conteúdo de exemplo
abaixo é genérico — troque pelo seu.
"""
import math, os
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance

# ================= CONFIG — edite aqui =================
MARCA = "SEU NOME  •  SUA PROFISSÃO"     # rodapé de cada slide
SAIDA = os.path.join(os.path.dirname(os.path.abspath(__file__)), "saida")
CAPA_IMAGEM = None   # caminho de uma imagem de capa (opcional; None = só o fundo)
FONT_DIR = "/usr/share/fonts/truetype/noto/"
W, H = 1080, 1350    # 4:5, formato de carrossel do Instagram

# Paleta
AMBER = (255, 176, 32)
CYAN = (64, 224, 255)
WHITE = (245, 248, 255)
MUT = (170, 182, 205)
FUNDO = (7, 11, 24)

# ================= CONTEÚDO — troque pelos seus slides =================
# (numero, kicker, titulo, corpo) — o corpo aceita \n\n entre parágrafos.
CAPA_KICKER = "BASTIDORES  •  IA NA PRÁTICA"
CAPA_TITULO = "EU NÃO FAÇO TUDO SOZINHO."
CAPA_TITULO2 = "MONTEI UM SISTEMA QUE TRABALHA COMIGO."
CAPA_SUB = "Como eu organizo minhas ferramentas de IA pra produzir todo dia — sem depender da minha memória em cada etapa."

SLIDES = [
    (2, "O PROBLEMA", "Tarefa repetida todo dia não escala.",
     "Se a mesma tarefa depende de você lembrar cada passo, ela para no dia em que você para.\n\nEu não precisava de mais esforço. Precisava de estrutura."),
    (3, "A ESTRUTURA", "Não é um truque. É um processo.",
     "Dividi o trabalho em etapas, como numa linha de produção: cada etapa tem entrada, responsável e saída.\n\nQuem cria não é quem aprova. Quem produz não é quem publica."),
    (4, "A MEMÓRIA", "A IA esquece. O arquivo, não.",
     "Tudo que eu aprendo fazendo fica registrado num arquivo: regras, erros já cometidos e o jeito certo de fazer.\n\nAntes de agir, o sistema relê a memória. Erro repetido vira regra nova."),
    (5, "A ESTEIRA", "Cada entrega atravessa uma esteira.",
     "Ideia » rascunho » revisão » visual » conferência » publicação.\n\nEtapa por etapa, com responsável em cada uma. Nada sai pela metade, nada pula a fila."),
    (6, "QUALIDADE", "Tem portão. E tem juiz.",
     "Antes de publicar, a entrega é conferida inteira por quem não produziu. Defeito grande? Volta pra correção na hora.\n\nSó passa o que eu teria orgulho de assinar."),
    (7, "MEU PAPEL", "Eu desenho. O sistema executa.",
     "Eu defino a estrutura, as regras e as decisões que importam.\n\nA operação roda sozinha — do celular, sem precisar de computador."),
    (8, "RESUMO", "Não é um prompt. É um sistema.",
     "Um prompt gera um texto. Um sistema gera resultado todo dia.\n\nSegue pra acompanhar os bastidores dessa construção.\n\nComenta SISTEMA se quer ver a próxima parte."),
]

# ================= MOTOR (não precisa mexer) =================
def font(n, s):
    return ImageFont.truetype(FONT_DIR + n, s)

def BLACK(s): return font("NotoSans-Black.ttf", s)
def BOLD(s): return font("NotoSans-Bold.ttf", s)
def MED(s): return font("NotoSans-Medium.ttf", s)

def bg():
    im = Image.new("RGB", (W, H), FUNDO)
    d = ImageDraw.Draw(im, "RGBA")
    for y in range(H):
        t = y / H
        d.line([(0, y), (W, y)], fill=(int(7 + 10 * t), int(11 + 8 * t), int(24 + 26 * (1 - t))))
    def hexp(cx, cy, r):
        return [(cx + r * math.cos(math.radians(60 * i - 30)),
                 cy + r * math.sin(math.radians(60 * i - 30))) for i in range(6)]
    for row in range(9):
        for col in range(7):
            cx = 620 + col * 92 + (46 if row % 2 else 0)
            cy = 760 + row * 80
            d.polygon(hexp(cx, cy, 48), outline=(255, 176, 32, 28), width=2)
    for i in range(40):
        x = (i * 173) % W
        y = (i * 291) % H
        d.ellipse([x, y, x + 3, y + 3], fill=(120, 200, 255, 70))
    d.rectangle([0, 0, 14, H], fill=AMBER)
    return im

def wrap(d, text, f, maxw):
    words = text.split()
    lines, cur = [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if d.textlength(t, font=f) <= maxw:
            cur = t
        else:
            lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines

def text(d, x, y, s, f, fill=WHITE, lh=1.12, maxw=920):
    for para in s.split("\n"):
        if not para.strip():
            y += int(f.size * 0.7)
            continue
        for ln in wrap(d, para, f, maxw):
            d.text((x, y), ln, font=f, fill=fill)
            y += int(f.size * lh)
    return y

def footer(d, n, total):
    d.text((72, H - 92), MARCA, font=BOLD(25), fill=MUT)
    d.text((W - 150, H - 98), f"{n:02d}/{total:02d}", font=BOLD(30), fill=AMBER)
    for i in range(total):
        x = W // 2 - (total * 26) // 2 + i * 26
        d.ellipse([x, H - 48, x + 12, H - 36], fill=AMBER if i == n - 1 else (70, 82, 110))

def slide(n, kicker, title, body, total, accent=AMBER, tsize=86):
    im = bg()
    d = ImageDraw.Draw(im, "RGBA")
    d.rounded_rectangle([72, 84, 72 + d.textlength(kicker, font=BOLD(28)) + 44, 140],
                        28, fill=(255, 176, 32, 28), outline=accent, width=2)
    d.text((94, 96), kicker, font=BOLD(28), fill=accent)
    y = text(d, 72, 210, title, BLACK(tsize), WHITE, 1.05, 930)
    d.rectangle([72, y + 18, 232, y + 30], fill=accent)
    d.text((720, 800), str(n), font=BLACK(300), fill=(74, 56, 18))
    text(d, 72, y + 70, body, MED(44), MUT, 1.38, 900)
    footer(d, n, total)
    return im

def capa(total):
    im = bg()
    if CAPA_IMAGEM and os.path.exists(CAPA_IMAGEM):
        ban = Image.open(CAPA_IMAGEM).convert("RGB")
        ban = ban.resize((W, int(W * ban.height / ban.width)))
        ban = ImageEnhance.Brightness(ban).enhance(0.85)
        im.paste(ban, (0, H - ban.height - 130))
        ov = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        od = ImageDraw.Draw(ov)
        for y in range(H - 700, H):
            od.line([(0, y), (W, y)], fill=(7, 11, 24, int(220 * (y - (H - 700)) / 700)))
        im = Image.alpha_composite(im.convert("RGBA"), ov).convert("RGB")
    d = ImageDraw.Draw(im, "RGBA")
    d.rectangle([0, 0, 14, H], fill=AMBER)
    d.text((72, 90), CAPA_KICKER, font=BOLD(30), fill=AMBER)
    y = text(d, 72, 170, CAPA_TITULO, BLACK(96), WHITE, 1.05, 940)
    y = text(d, 72, y + 10, CAPA_TITULO2, BLACK(72), AMBER, 1.08, 940)
    text(d, 72, y + 36, CAPA_SUB, MED(42), WHITE, 1.3, 900)
    d.rounded_rectangle([72, H - 250, 470, H - 170], 40, fill=AMBER)
    d.text((112, H - 232), "ARRASTA  »", font=BOLD(38), fill=(10, 12, 20))
    footer(d, 1, total)
    return im

def main():
    os.makedirs(SAIDA, exist_ok=True)
    total = 1 + len(SLIDES)
    slides = [capa(total)]
    for n, k, t, b in SLIDES:
        slides.append(slide(n, k, t, b, total, tsize=82 if len(t) < 34 else 74))
    for i, im in enumerate(slides, 1):
        im.save(f"{SAIDA}/slide-{i:02d}.jpg", quality=92)
    cs = Image.new("RGB", (W // 2 * 4, H // 2 * 2), (20, 20, 20))
    for i, im in enumerate(slides):
        cs.paste(im.resize((W // 2, H // 2)), ((i % 4) * W // 2, (i // 4) * H // 2))
    cs.save(f"{SAIDA}/contato.jpg", quality=88)
    print("ok", len(slides), "slides em", SAIDA)

if __name__ == "__main__":
    main()
