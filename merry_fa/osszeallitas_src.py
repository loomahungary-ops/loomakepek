# Képes összeszerelési útmutató (HTML -> PDF Playwrighttal).
# Futtatás: python3 osszeallitas_src.py  -> OSSZEALLITAS.html, majd node-dal PDF.
import base64, pathlib

HERE = pathlib.Path(__file__).parent
IMG = HERE / "renders" / "osszeallitas"

STEPS = [
    ("01", "A falap előkészítve",
     "A lap ki van fúrva a sablon szerint, le van festve és lakkozva. Minden fekete pontba bele van nyomva egy "
     "<b>S01 illesztőhüvely</b> (36 db): ezek 2 mm-t állnak ki a lapból. Ha egy hüvely laza, tegyél a fészekbe "
     "egy csepp pillanatragasztót. A két lila pont a vitorlatartó pálcák helye.",
     ["S01 hüvely × 36", "falap (kifúrva, festve, lakkozva)"]),
    ("02", "Nyakláncakasztók (H01–H06)",
     "A 6 fekete PETG kampó két hármas csoportban kerül fel, bal és jobb felül. Mindegyik hátulján két mélyedés "
     "van: ezekkel ültesd rá a kampót a két hüvelyre, a <b>horoggal kifelé és fölfelé</b>. A kampókat egyelőre "
     "csak helyezd fel, a csavarok a 9. lépésben jönnek.",
     ["H01–H06 kampó", "2 hüvely / kampó"]),
    ("03", "Fülbevaló-panelek",
     "Előbb ragaszd össze az asztalon: a <b>vitorla-panelre (M15)</b> a felső rudat (M17), a <b>térképre (M16)</b> "
     "a felső és az alsó tekercset (M18, M19). Epoxi kell hozzá, 5 perc kötés. Utána a bal oldali vitorla és a "
     "jobb oldali térkép 4–4 lábbal ül rá a hüvelyekre.",
     ["M15 + M17 (bal)", "M16 + M18 + M19 (jobb)"]),
    ("04", "A hajó modul (robbantott nézet)",
     "Ezt az egészet <b>az asztalon</b> raktok össze, és egyben kerül fel a lapra.<br>"
     "① A két hajótestfelet (M01 orr, M02 tat) 2 csappal és epoxival illeszd össze.<br>"
     "② A tatfedélzetre ragaszd fel a 2 mandarinfát (M35, M36).<br>"
     "③ Dugd a főárbocot (M30) a hajótest furatába.<br>"
     "④ Az árbocra fűzd fel alulról felfelé: az <b>árboc-nyerget (M05)</b>, az <b>árboc–rúd keresztet (M06)</b>, "
     "a keresztbe tolt <b>vitorlarudat (M31)</b>, és a rúd közepére a <b>kötél-X sapkát (M07)</b>.<br>"
     "⑤ Az árboc tetejére jön az <b>árbockosár (M03)</b>, bele a <b>zászlórúd (M32)</b> és a <b>zászló (M04)</b>.",
     ["M01, M02 hajótest", "M30 árboc, M31 rúd", "M05, M06, M07", "M03, M32, M04", "M35, M36 fák"]),
    ("05", "A hajó fel a lapra",
     "<b>Még mielőtt az epoxi az árbocon megkötne</b>, tedd fel a hajót a hüvelyekre (2 a hajótest alján, "
     "1 az orrnál). Így a nyereg és a kereszt pontosan a lapra simul. Közben dugd be a két "
     "<b>vitorlatartó pálcát (M33, M34)</b> a lila furatokba, egy csepp epoxival.",
     ["kész hajó modul", "M33, M34 pálca"]),
    ("06", "Nagyvitorla",
     "A festett <b>nagyvitorlát (M10)</b> a Jolly Rogerrel a két pálca végére és a vitorlarúdra ragaszd, "
     "epoxival vagy átlátszó szerelőragasztóval. Hátul ne nyomd túl erősen, hogy hasas maradjon.",
     ["M10 nagyvitorla"]),
    ("07", "A kosfej",
     "A nyakra (M11) ragaszd a fejet (M12), a fejre a két szarvat (M13, M14). A szarvaknak a fejben "
     "kis fészkük van, csak egyféleképpen illenek. A kész kos 2 hüvelyre ül rá a hajó orra előtt.",
     ["M11 nyak", "M12 fej", "M13, M14 szarvak"]),
    ("08", "A polc",
     "A két polcfelet (M22, M23) <b>3 db Ø3 mm-es csappal és epoxival</b> illeszd össze az asztalon, "
     "egy egyenes léc mellett. A kész polc 10 hüvelyre ül rá, a konzolokkal lefelé.",
     ["M22 + M23 polc", "3 db Ø3 csap"]),
    ("09", "Csavarozás hátulról",
     "Fektesd a lapot az elejére egy összehajtott, puha törölközőre. Hátulról hajtsd be a <b>19 db 3×12 mm-es "
     "süllyesztett fejű csavart</b> a piros jelölt furatokba. Kézi csavarhúzóval, finoman: amikor a fej a "
     "süllyesztésbe simul, állj meg, különben a műanyagban kifordul.<br>"
     "Darabszám: kampók 6, panelek 4, hajótest 2, kos 1, polc 6.",
     ["19 csavar 3×12 A2"]),
    ("10", "A polc tárgyai",
     "A polcra kerül a <b>kincsesláda (M26 test + M27 fedél)</b>, a <b>3 gyűrűkúp (M24)</b> és a <b>tálca (M25)</b>. "
     "Ezek szabadon állnak, nincsenek rögzítve. A kúpok alján szilikon csúszásgátló pötty van, a "
     "láda fedele csak rá van téve.",
     ["M26 + M27 láda", "M24 × 3 kúp", "M25 tálca"]),
    ("11", "Kész!",
     "A hátoldalra 8 VHB csík kerül, és fel lehet ragasztani a csempére (a csempét előtte zsírtalanítsd). "
     "<b>24 óráig ne akassz rá semmit</b>, utána jöhetnek az ékszerek.",
     []),
]

def img(n):
    return "data:image/jpeg;base64," + base64.b64encode((IMG / f"lepes_{n}.jpg").read_bytes()).decode()

css = """
@page { size: A4; margin: 12mm; }
body { font-family: 'DejaVu Sans', sans-serif; color: #1d2733; font-size: 10.5pt; }
h1 { font-size: 22pt; margin: 0 0 4px; color: #123c69; }
.sub { color: #555; margin-bottom: 10px; }
.step { page-break-inside: avoid; margin: 0 0 9mm; }
.step h2 { font-size: 14pt; margin: 0 0 4px; color: #123c69; }
.num { display: inline-block; background: #e8742a; color: white; border-radius: 50%; width: 26px; height: 26px;
       text-align: center; line-height: 26px; margin-right: 8px; font-size: 12pt; }
.step img { width: 100%; border-radius: 6px; border: 1px solid #ccc; }
.tags span { display: inline-block; background: #eef3f8; border: 1px solid #c9d6e4; border-radius: 10px;
             padding: 1px 8px; margin: 3px 4px 0 0; font-size: 9pt; }
p { margin: 4px 0; line-height: 1.4; }
.box { background: #fff6e8; border: 1px solid #f0c98a; border-radius: 6px; padding: 8px 10px; margin: 8px 0 12px; }
table { border-collapse: collapse; width: 100%; font-size: 9.5pt; }
td, th { border: 1px solid #ccd; padding: 3px 6px; text-align: left; }
"""

intro = """
<h1>Going Merry ékszertartó – összeszerelés</h1>
<div class="sub">40 × 30 cm falap · 3D nyomtatott részek · illesztőhüvelyes rögzítés</div>
<div class="box"><b>A rögzítés elve:</b> a lapba fúrt Ø6 mm-es fészkekbe kis fekete <b>hüvelyek</b> kerülnek.
Minden nyomtatott rész hátulján mélyedések vannak, amelyek pontosan ezekre a hüvelyekre illenek, így minden
alkatrész csak a saját helyére, egyféleképpen tehető fel. A terhelt részeket (kampók, polc, panelek, hajó, kos)
<b>hátulról csavar</b> húzza a lapra. A díszeket (vitorla, fák, árboc részei, kos szarvai) <b>epoxi</b> fogja.</div>
<table>
<tr><th>Kell hozzá</th><th>Mennyi</th></tr>
<tr><td>Kinyomtatott alkatrészek (3 tálca)</td><td>minden M-, H- és S-jelű rész</td></tr>
<tr><td>3×12 mm süllyesztett fejű A2 rozsdamentes facsavar</td><td>19 (vegyél 20-at)</td></tr>
<tr><td>Ø3 mm-es csap (pl. 3 mm-es fémrúd vagy fogpiszkáló-darab)</td><td>5 (2 hajó + 3 polc)</td></tr>
<tr><td>5 perces kétkomponensű epoxi, pillanatragasztó</td><td>1–1</td></tr>
<tr><td>Szilikon csúszásgátló pötty Ø20</td><td>3</td></tr>
<tr><td>VHB kétoldalú szalag</td><td>8 × 10 cm</td></tr>
</table>
<p style="margin-top:8px">A festést és lakkozást <b>az összeszerelés előtt</b> érdemes elvégezni, külön a lapon és
külön az alkatrészeken (a részletek a TERV_FA.md-ben vannak). A narancssárgán kiemelt részek kerülnek fel
az adott lépésben.</p>
"""

parts = [f"<html><head><meta charset='utf-8'><style>{css}</style></head><body>", intro]
for n, title, text, tags in STEPS:
    t = "".join(f"<span>{x}</span>" for x in tags)
    parts.append(f"<div class='step'><h2><span class='num'>{int(n)}</span>{title}</h2>"
                 f"<img src='{img(n)}'><p>{text}</p><div class='tags'>{t}</div></div>")
parts.append("</body></html>")
(HERE / "out" / "osszeallitas.html").write_text("".join(parts), encoding="utf-8")
print("ok")
