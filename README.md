# Frida & Mina: prévia do site

Landing da Frida & Mina, sorveteria artesanal na R. Artur de Azevedo, 1147, Pinheiros, São Paulo/SP (05404-013).

## Gerar

Dentro de `site/`:

```
python3 assets-src/build.py     # index.html, favicon.svg, robots.txt, sitemap.xml
python3 assets-src/make_og.py   # og-image.jpg (1200x630)
```

- `assets-src/index.src.html`: a página (CSS e JS no próprio arquivo). Fontes: Shrikhand (títulos) e Epilogue (corpo).
- `assets-src/marca.py`: logo redesenhado em vetor. A casquinha de três bolas com o "&" cursivo vazado e a assinatura "FRIDA & MINA" em traço fino arredondado, como na fachada e no fim dos reels. `logo.svg` é a versão escura.
- `PREVIEW = True` em `build.py` liga o `noindex`. Trocar para `False` quando a loja aprovar.

## WhatsApp

`WHATSAPP_NUMBER` fica no começo do `<script>`. Está vazio na prévia (aparece o aviso de prévia). O link wa.me/message da bio abre a conta comercial "Frida & Mina Sorveteria" no número (11) 2579-1444: preencher `551125791444` só depois de a loja autorizar.

## Testes rápidos

- Horário: `?t=HH:MM&d=N` (0 = domingo), ex.: `?t=23:00&d=2` (fechado).
- Signo da vez: `?m=MES-DIA`, ex.: `?m=12-25` (Capricórnio).

## Dados

- Horário: bio do Instagram (2ª a 6ª 12h às 22h, sáb 11h às 22h, dom 11h às 21h), igual ao Google no domingo.
- Delivery: horários do Linktree; links do iFood e do 99Food da bio.
- Sabores: reels de 05/11, 18/11 e 21/11/2026. Sem preços nem tamanhos de pote (a lousa da loja aparece num post, mas pequena demais para ler com certeza).

## Fotos

Todas do Instagram público da loja (@fridaemina), só para a prévia:

- `img/casquinha-cobogo.jpg`: post de 08/11/2026 (ingredientes de parceiros);
- `img/sanduiche.jpg`: post de 26/11/2026;
- `img/vitrine-cubas.jpg`: post de 19/11/2026;
- `img/casquinha-1147.jpg`: post de 15/11/2026, recortado para tirar o texto do feriado;
- `img/fachada-listras.jpg`: post de 28/11/2026, só a faixa de cima (a foto inteira tem um bebê no carrinho, que ficou de fora);
- `img/signo-escorpiao.jpg`: post de 03/11/2026, recortado acima do texto;
- `img/casquinha-crocante.jpg` e `img/cuba-flocos.jpg`: quadros do reel de 21/11/2026;
- `img/potinhos.jpg`: quadro do reel de 18/11/2026;
- `img/sorbet-goiaba.jpg`: quadro do reel de 05/11/2026.
