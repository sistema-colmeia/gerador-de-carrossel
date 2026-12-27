# gerador-de-carrossel — carrosséis de Instagram com Python + Pillow

Gera um carrossel completo (capa + slides 1080×1350) a partir de uma
lista de textos no próprio script: fundo com degradê e hexágonos,
tipografia forte, kicker em selo, numeração, barra de progresso em
bolinhas e uma **folha de contato** com todos os slides pra conferir
o conjunto antes de postar.

![Folha de contato do exemplo](exemplo/contato.jpg)

## Como usar

```bash
pip install pillow
python3 gerar_carrossel.py
# -> saida/slide-01.jpg ... slide-08.jpg + saida/contato.jpg
```

1. Edite a seção **CONFIG** (sua marca no rodapé, imagem de capa
   opcional).
2. Edite a lista **SLIDES** e os textos da capa — o conteúdo de
   exemplo é genérico, troque pelo seu.
3. Rode o script. Os slides saem numerados, prontos pra subir.

## O que o motor faz por você

- **Quebra de texto automática** medindo a largura real da fonte
  (nada de título estourando o slide)
- Título com tamanho adaptado ao comprimento
- Número gigante da página em marca d'água
- Rodapé com marca, contador `03/08` e progresso em bolinhas
- Capa com imagem opcional + degradê de leitura por cima

## Requisitos

- Python 3 + Pillow
- Uma fonte sans forte — o padrão procura **Noto Sans** em
  `/usr/share/fonts/truetype/noto/` (ajuste `FONT_DIR` no script)

A pasta [`exemplo/`](exemplo/) traz os 8 slides gerados com o
conteúdo de exemplo, pra você ver o resultado antes de rodar.

## De onde veio

O motor é o mesmo que produz carrosséis reais publicados — fundo,
tipografia e folha de contato são os da produção; só o conteúdo de
exemplo é genérico.

## Licença

MIT — ver [LICENSE](LICENSE).

---

## English summary

**gerador-de-carrossel** — generate a full Instagram carousel
(cover + 1080×1350 slides) from a text list in the script, using
Python + Pillow: gradient/hexagon background, strong typography,
auto text wrapping measured on the real font, page watermarks,
progress dots and a contact sheet to review the set. Example output
included in `exemplo/`. MIT licensed.
