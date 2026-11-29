"""Gera ../og-image.jpg (1200x630), a prévia do link no WhatsApp. Uso: python3 assets-src/make_og.py
Regras: nome/logo grande e legível, frase que diz o que é, uma foto real ou o logo grande,
1 ou 2 selos verdadeiros (nota do Google, bairro). JPEG abaixo de 300 KB."""
import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import marca
from playwright.sync_api import sync_playwright
HERE = pathlib.Path(__file__).resolve().parent; IMG = (HERE.parent / "img").as_uri()
LOGO = marca.logo("#ffffff", "#6f3a48")
HTML = f"""<!DOCTYPE html><html><head><meta charset="utf-8">
<link href="https://fonts.googleapis.com/css2?family=Epilogue:wght@500;700;800&family=Shrikhand&display=swap" rel="stylesheet">
<style>*{{margin:0;padding:0;box-sizing:border-box}} body{{width:1200px;height:630px;overflow:hidden;background:#f7ecdc;font-family:Epilogue,sans-serif;position:relative}}
.esq{{position:absolute;left:0;top:0;width:690px;height:630px;background:#6f3a48;padding:50px 60px;color:#fff}}
.logo{{width:380px}} .logo svg{{width:100%;height:auto}}
h1{{font-family:Shrikhand,serif;font-weight:400;font-size:60px;line-height:1.04;color:#e7cb8a;margin:26px 0 16px}}
p{{font-size:27px;line-height:1.35;color:#f6e3dc;font-weight:500}}
.selos{{display:flex;gap:12px;margin-top:24px}}
.selos span{{background:#fff;color:#6f3a48;font-weight:800;font-size:23px;padding:9px 18px;border-radius:999px}}
.foto{{position:absolute;right:58px;top:52px;width:430px;height:500px}}
.foto svg{{width:100%;height:100%}}
.listras{{position:absolute;left:0;bottom:0;width:1200px;height:92px}}
</style></head><body>
<div class="esq"><div class="logo">{LOGO}</div><h1>Sorvetes e casquinhas artesanais</h1><p>Desde 2013 em Pinheiros, São Paulo.</p>
<div class="selos"><span>4,6 no Google</span><span>R. Artur de Azevedo, 1147</span></div></div>
<div class="foto"><svg viewBox="0 0 100 116"><defs><clipPath id="c"><circle cx="50" cy="25" r="22"/><circle cx="27" cy="45" r="21"/><circle cx="73" cy="45" r="21"/><rect x="6" y="40" width="88" height="74" rx="16"/></clipPath></defs>
<g fill="#e7cb8a" transform="translate(3 3)"><circle cx="50" cy="25" r="22"/><circle cx="27" cy="45" r="21"/><circle cx="73" cy="45" r="21"/><rect x="6" y="40" width="88" height="70" rx="16"/></g>
<image href="{IMG}/casquinha-cobogo.jpg" x="0" y="0" width="100" height="116" preserveAspectRatio="xMidYMid slice" clip-path="url(#c)"/></svg></div>
<svg class="listras" viewBox="0 0 1200 92" preserveAspectRatio="none"><path d="M0 30C200 4 360 56 600 30S960 6 1200 26V92H0Z" fill="#e9a996"/><path d="M0 52C220 30 400 74 640 52S1000 30 1200 50V92H0Z" fill="#e7cb8a"/><path d="M0 64C220 48 420 86 660 70S1000 50 1200 68" fill="none" stroke="#9eced0" stroke-width="7"/><path d="M0 78C240 64 440 96 700 82S1020 66 1200 80V92H0Z" fill="#b0403a"/></svg>
</body></html>"""
tmp = HERE / "og-image.html"; tmp.write_text(HTML, encoding="utf-8")
with sync_playwright() as p:
    b = p.chromium.launch(); pg = b.new_page(viewport={"width": 1200, "height": 630})
    pg.goto(tmp.as_uri()); pg.wait_for_load_state("networkidle"); pg.evaluate("document.fonts.ready"); pg.wait_for_timeout(500)
    pg.screenshot(path=str(HERE.parent / "og-image.jpg"), type="jpeg", quality=86); b.close()
kb = (HERE.parent / "og-image.jpg").stat().st_size // 1024
print("og-image.jpg", kb, "KB", "(ATENÇÃO: acima de 300 KB)" if kb > 300 else "")
