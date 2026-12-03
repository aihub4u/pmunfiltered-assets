"""Markdown guide -> branded A4 PDF. Usage: python3 build_pdf.py src.md out.pdf "Title" "Subtitle" """
import sys, subprocess, os, markdown
src, out, title, sub = sys.argv[1:5]
body = markdown.markdown(open(src).read(), extensions=["tables", "fenced_code"])
css = """
@page { size: A4; margin: 16mm 15mm 18mm; }
* { box-sizing: border-box; }
body { font-family: 'Inter', sans-serif; color: #0F1B2D; font-size: 10.4pt; line-height: 1.45; margin: 0; }
.cover { height: 263mm; background: #0F1B2D; color: #fff; border-radius: 6mm; padding: 26mm 18mm; position: relative; page-break-after: always; overflow: hidden; }
.cover .tag { display: inline-block; background: #FFB020; color: #0F1B2D; font-weight: 800; padding: 2mm 5mm; border-radius: 20mm; font-size: 11pt; letter-spacing: 1px; }
.cover h1 { font-family: 'Inter Display'; font-weight: 900; font-size: 46pt; line-height: 1.02; margin: 14mm 0 6mm; letter-spacing: -1px; }
.cover h1 span { color: #FFB020; }
.cover p { font-size: 14pt; color: #C9D2E0; max-width: 140mm; }
.cover .steps { margin-top: 16mm; display: grid; grid-template-columns: repeat(5, 1fr); gap: 3mm; }
.cover .steps div { border: 1.2mm solid #FFB020; border-radius: 3mm; padding: 3mm; font-weight: 900; font-size: 18pt; text-align: center; color: #FFB020; }
.cover .foot { position: absolute; bottom: 18mm; left: 18mm; right: 18mm; display: flex; justify-content: space-between; font-weight: 800; font-size: 12pt; }
.cover .burst { position: absolute; right: -40mm; top: -40mm; width: 140mm; height: 140mm; border-radius: 50%; background: radial-gradient(circle, rgba(255,176,32,.25), rgba(255,176,32,0) 70%); }
h2 { font-family: 'Inter Display'; font-weight: 900; font-size: 19pt; margin: 7mm 0 3mm; padding-left: 4mm; border-left: 2.2mm solid #FFB020; page-break-after: avoid; }
h2:first-of-type { margin-top: 0; }
table { width: 100%; border-collapse: collapse; margin: 3mm 0 4mm; font-size: 9.4pt; page-break-inside: avoid; }
th { background: #0F1B2D; color: #fff; text-align: left; padding: 2.2mm 2.5mm; font-weight: 700; }
td { padding: 2.2mm 2.5mm; border-bottom: 0.3mm solid #E3E0D8; vertical-align: top; }
tr:nth-child(even) td { background: #F7F5F0; }
pre { background: #F7F5F0; border: 0.4mm solid #E3E0D8; border-left: 1.6mm solid #22C55E; padding: 3mm 4mm; border-radius: 2mm; font-size: 9.4pt; white-space: pre-wrap; page-break-inside: avoid; }
code { font-family: 'DejaVu Sans Mono', monospace; }
ul, ol { padding-left: 6mm; } li { margin: 1mm 0; }
strong { color: #0F1B2D; }
a { color: #C2410C; text-decoration: none; font-weight: 700; }
.end { margin-top: 10mm; background: #FFB020; border-radius: 4mm; padding: 6mm 8mm; font-weight: 800; font-size: 13pt; page-break-inside: avoid; }
"""
html = f"""<!doctype html><html><head><meta charset="utf-8"><title>College to PM Playbook · PM Unfiltered</title><style>{css}</style></head><body>
<div class="cover"><div class="burst"></div><span class="tag">FREE GUIDE</span>
<h1>{title}</h1><p>{sub}</p>
<div class="steps">{''.join(f'<div>{i}</div>' for i in range(1, 11))}</div>
<div class="foot"><span>@pmunfiltered.in</span><span style="color:#FFB020">PM UNFILTERED</span></div></div>
{body}
<div class="end">Want one step a day, with jokes? Follow @pmunfiltered.in on Instagram, and send this guide to a batchmate who needs it.</div>
</body></html>"""
tmp = os.path.abspath(out) + ".html"; open(tmp, "w").write(html)
js = f"""const {{chromium}} = require('/home/claude/pmunfiltered-assets/tools/stick/node_modules/playwright');
(async () => {{ const b = await chromium.launch({{executablePath: '/opt/pw-browsers/chromium-1243/chrome-linux64/chrome'}});
const p = await b.newPage(); await p.goto('file://{tmp}'); await p.pdf({{path: '{os.path.abspath(out)}', format: 'A4', printBackground: true,
displayHeaderFooter: true, headerTemplate: '<span></span>', footerTemplate: '<div style="font-size:8px;width:100%;text-align:center;color:#888">College to PM Playbook · @pmunfiltered.in · page <span class=pageNumber></span></div>', margin: {{top:'16mm',bottom:'18mm',left:'15mm',right:'15mm'}}}}); await b.close(); }})();"""
open("/tmp/pdf.js", "w").write(js)
subprocess.run(["node", "/tmp/pdf.js"], check=True); os.remove(tmp); print("pdf ->", out)
