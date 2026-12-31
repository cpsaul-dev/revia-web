"""Crea la web a partir de los .md: pip install markdown && python3 generar.py <carpeta de salida>"""
import re, sys, pathlib, markdown
here = pathlib.Path(__file__).parent; out = pathlib.Path(sys.argv[1]); out.mkdir(parents=True, exist_ok=True)
PAGES = [  # name, language, other language, description
 ("index","es","en","Revia, app para revisar y diseñar interfaces."),("privacidad","es","privacy","Cómo trata Revia tus datos."),
 ("aviso-legal","es","legal","Condiciones de uso de Revia."),("en","en","index","Revia, an app to review and design interfaces."),
 ("privacy","en","privacidad","How Revia handles your data."),("legal","en","aviso-legal","Terms of use of Revia.")]
NAV = {"es":[("index","Inicio"),("privacidad","Política de privacidad"),("aviso-legal","Aviso legal")],
       "en":[("en","Home"),("privacy","Privacy policy"),("legal","Legal notice")]}
CSS = """*{box-sizing:border-box;min-width:0}:root{color-scheme:light}
body{margin:0;background:#fff;color:#1d1a2e;font:17px/1.6 "Segoe UI",Roboto,"Helvetica Neue",Arial,sans-serif;overflow-wrap:break-word}
header{background:#5134cf;color:#fff}header>div,main,footer{max-width:760px;margin:auto;padding:20px}
header a{color:inherit;text-decoration:none}.top{display:flex;justify-content:space-between;align-items:center;gap:16px}
.brand{display:flex;align-items:center;gap:10px;font-weight:700;font-size:20px;min-height:44px}.brand svg{width:34px;height:34px}
.lang{padding:10px 0;text-decoration:underline!important;text-underline-offset:3px}
nav{display:flex;flex-wrap:wrap;gap:4px 24px;margin-top:14px}nav a{padding:10px 0;text-decoration:underline;text-decoration-color:transparent;text-underline-offset:6px;text-decoration-thickness:3px}nav a[aria-current]{text-decoration-color:#89f4d6}
h1{font-size:clamp(32px,7vw,46px);line-height:1.08;margin:44px 0 28px;text-wrap:balance}
h2{font-size:25px;line-height:1.2;margin:52px 0 12px;color:#4328b5;text-wrap:balance}h3{font-size:19px;margin:32px 0 8px}
main{padding-bottom:40px}a{color:#4328b5}li{margin:7px 0}ul{padding-left:22px}
.sum{background:#e3faf3;border-radius:28px;padding:26px 28px 18px;margin:32px 0}.sum h2{margin-top:0}
table{width:100%;border-collapse:collapse}thead{display:none}td{border-top:1px solid #d6d1ea;padding:12px 12px 12px 0;vertical-align:top}tr:last-child td{border-bottom:1px solid #d6d1ea}td:first-child{width:38%}
code{background:#f0edfb;padding:1px 5px;border-radius:4px}footer{border-top:1px solid #d6d1ea;font-size:15px}:focus-visible{outline:3px solid #89f4d6;outline-offset:2px}"""
LOGO = '<svg viewBox="22 18 72 68" aria-hidden="true"><path fill="#fff" fill-rule="evenodd" d="M34,32H52C72,32 76,54 61,62L74,77H60L46,59V77H34ZM46,42V54H52C61,54 61,42 52,42Z"/><path fill="#89f4d6" d="M74,26Q75,36 85,37Q75,38 74,48Q73,38 63,37Q73,36 74,26Z"/></svg>'
for name, lang, other, about in PAGES:
    text = (here/f"{name}.md").read_text(encoding="utf-8")
    title, body = re.match(r"# ([^\n]+)\n(.*)", text, re.S).groups()
    body = markdown.markdown(body, extensions=["tables","md_in_html"])
    home = NAV[lang][0][0]; olang, label = ("en","English") if lang=="es" else ("es","Español")
    nav = "".join(f'<a href="{p}.html"{" aria-current=page" if p==name else ""}>{t}</a>' for p,t in NAV[lang])
    (out/f"{name}.html").write_text(f'''<!DOCTYPE html>
<html lang="{lang}"><head><meta charset="utf-8"><title>{title}</title>
<meta name="claude:search" content="{about}">
<meta name="description" content="{about}"><meta name="viewport" content="width=device-width,initial-scale=1">
<style>{CSS}</style></head><body>
<header><div><div class="top"><a class="brand" href="{home}.html">{LOGO}Revia</a><a class="lang" href="{other}.html" lang="{olang}" hreflang="{olang}">{label}</a></div><nav>{nav}</nav><h1>{title}</h1></div></header>
<main>
{body}
</main><footer>Saúl Castellano Pacheco · <a href="mailto:hello@cpsaul.com">hello@cpsaul.com</a></footer></body></html>''', encoding="utf-8")
