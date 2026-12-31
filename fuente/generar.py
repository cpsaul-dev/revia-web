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
header{background:#17123a;color:#fff}header>div,main,footer{max-width:760px;margin:auto;padding:20px}
header a{color:inherit;text-decoration:none}.top{display:flex;justify-content:space-between;align-items:center;gap:16px}
.brand{display:flex;align-items:center;gap:10px;font-weight:700;font-size:20px;min-height:44px}.brand img{width:42px;height:42px;margin:-2px}
.lang{padding:10px 0;text-decoration:underline!important;text-underline-offset:3px}
nav{display:flex;flex-wrap:wrap;gap:4px 24px;margin-top:14px}nav a{padding:10px 0;text-decoration:underline;text-decoration-color:transparent;text-underline-offset:6px;text-decoration-thickness:3px}nav a[aria-current]{text-decoration-color:#89f4d6}
h1{font-size:clamp(32px,7vw,46px);line-height:1.08;margin:44px 0 28px;text-wrap:balance}
h2{font-size:25px;line-height:1.2;margin:52px 0 12px;color:#4328b5;text-wrap:balance}h3{font-size:19px;margin:32px 0 8px}
main{padding-bottom:40px}a{color:#4328b5}li{margin:7px 0}ul{padding-left:22px}
.sum{background:#e3faf3;border-radius:28px;padding:26px 28px 18px;margin:32px 0}.sum h2{margin-top:0}
table{width:100%;border-collapse:collapse}thead{display:none}td{border-top:1px solid #d6d1ea;padding:12px 12px 12px 0;vertical-align:top}tr:last-child td{border-bottom:1px solid #d6d1ea}td:first-child{width:38%}
code{background:#f0edfb;padding:1px 5px;border-radius:4px}footer{border-top:1px solid #d6d1ea;font-size:15px}:focus-visible{outline:3px solid #89f4d6;outline-offset:2px}
.home header>div,.home footer,.w{max-width:1160px;margin:auto;padding-left:20px;padding-right:20px}.home header{padding-bottom:clamp(36px,6vw,72px)}.home main{max-width:none;padding:0}
.hero{display:grid;grid-template-columns:minmax(0,5fr) minmax(0,7fr);gap:clamp(28px,4vw,56px);align-items:center;padding-top:clamp(28px,5vw,60px)}
.home h1{margin:0 0 20px;font-size:clamp(36px,5vw,56px);line-height:1.04}.hero p{font-size:19px;margin:0 0 22px}.state{display:inline-block;background:#89f4d6;color:#17123a;border-radius:18px;padding:12px 20px;font-weight:700}
img{display:block;max-width:100%;height:auto}.pair{position:relative;padding:0 0 26px 40px}.pc{border-radius:14px;border:6px solid #3a3266}.ph{border-radius:26px;border:7px solid #050410}.pair .ph{position:absolute;left:0;bottom:0;width:27%;border-radius:18px;border-width:5px}
.p .w{padding-top:clamp(44px,6vw,84px);padding-bottom:clamp(44px,6vw,84px)}.home h2{margin:0 0 16px;font-size:clamp(28px,4vw,42px);line-height:1.08;color:inherit}.lead{font-size:19px;max-width:38em;margin:0 0 32px}
.row{display:grid;grid-template-columns:minmax(0,300px) minmax(0,1fr);gap:clamp(28px,6vw,88px);align-items:center}.row ul,.more ul{margin:0;font-size:18px}.row li{margin:12px 0;max-width:36em}
.r{grid-template-columns:minmax(0,1fr) minmax(0,300px)}.r .ph{order:2}.mint{background:#e3faf3}.dark{background:#5134cf;color:#fff}.dark a{color:#fff}.dark .pc{border-color:#17123a}
.more ul{columns:2;column-gap:56px}.more li{break-inside:avoid;margin:0 0 14px}.tag{display:inline-block;background:#17123a;color:#fff;padding:4px 14px;border-radius:14px;font-weight:700;font-size:16px;margin-bottom:16px}
.home footer{border:0;padding-top:28px;padding-bottom:28px}.home footer p{margin:0 0 8px}
@media(max-width:760px){.hero,.row,.r{grid-template-columns:minmax(0,1fr)}.row .ph{order:2;max-width:280px;margin:auto}.more ul{columns:1}.pair{padding-left:24px}}"""
LOGO = '<img src="img/logo.svg" alt="" width="42" height="42">'
for name, lang, other, about in PAGES:
    home = NAV[lang][0][0]; olang, label = ("en","English") if lang=="es" else ("es","Español")
    front = name == home; cls = ' class="home"' if front else ""
    nav = "" if front else "<nav>"+"".join(f'<a href="{p}.html"{" aria-current=page" if p==name else ""}>{t}</a>' for p,t in NAV[lang])+"</nav>"
    if front:  # The front page is HTML: the title, the text beside the picture, and the sections.
        title = "Revia"; hero, body = (here/f"{name}.html").read_text(encoding="utf-8").split("<!-- secciones -->")
        links = "<nav>"+"".join(f'<a href="{p}.html">{t}</a>' for p,t in NAV[lang][1:])+"</nav>"
    else:
        text = (here/f"{name}.md").read_text(encoding="utf-8")
        title, body = re.match(r"# ([^\n]+)\n(.*)", text, re.S).groups(); hero = f"<h1>{title}</h1>"; links = ""
        body = markdown.markdown(body, extensions=["tables","md_in_html"])
    (out/f"{name}.html").write_text(f'''<!DOCTYPE html>
<html lang="{lang}"><head><meta charset="utf-8"><title>{title}</title>
<meta name="claude:search" content="{about}">
<meta name="description" content="{about}"><meta name="viewport" content="width=device-width,initial-scale=1"><link rel="icon" href="img/logo.svg" type="image/svg+xml">
<style>{CSS}</style></head><body{cls}>
<header><div><div class="top"><a class="brand" href="{home}.html">{LOGO}Revia</a><a class="lang" href="{other}.html" lang="{olang}" hreflang="{olang}">{label}</a></div>{nav}{hero}</div></header>
<main>
{body}
</main><footer>{links}<p>Saúl Castellano Pacheco · <a href="mailto:hello@cpsaul.com">hello@cpsaul.com</a></p></footer></body></html>''', encoding="utf-8")
