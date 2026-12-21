# Going Merry ékszertartó – falapos változat

![szemből](renders/front.png)

**Felépítés:** egy 450×300 mm-es festett rétegelt lemez, rajta 3D nyomtatott elemek. Fából csak a falap készül, minden más nyomtatott. A **6 nyakláncakasztó fekete PETG Matte**, festés nélkül. A többi alkatrész **PLA Matte**, kézzel festve.
3D látványterv: `latvanyterv_3d.html` (böngészőben megnyitható, forgatható).

## Elrendezés (mm, a falap bal alsó sarkától)

| Elem | Hely | Megjegyzés |
|---|---|---|
| Falap | 450 × 300 × 6, R15 sarkok | nyír rétegelt lemez, a horizont y = 122-nél |
| Going Merry relief | x 94–362, y 104–277 | a `merry/` modell 0,82-es méretben + 2 mandarinfa a taton |
| Kampók (6 db) | x 24/49/74 és 376/401/426, y 249–275 | 30 mm-re állnak ki a lapból, így a láncok a fülbevalók előtt lógnak |
| Fülbevaló-vitorla (bal) | x 14–84, y 128–228 | 18 pár fülbevaló |
| Térkép-tekercs (jobb) | x 372–436, y 128–222 | 18 pár fülbevaló |
| Polc | x 20–430, teteje y 44, 60 mm mély | 2 félből, 4 konzollal, elöl kis peremmel |
| Polcon | láda x 40–96 · 3 gyűrűkúp x 176/216/256 · tálca x 306–396 | |

## Alkatrészek

Az alkatrészlista az `out/parts.csv`-ben van, az STL-ek az `out/stl/` mappában, nyomtatási helyzetben.

- **Hajó (M01–M14, M30–M36):** hajótest 2 félből, árbockosár, zászló, nyereg, árboc-kereszt, kötél-X sapka, vitorla, kosfej (nyak, fej, 2 szarv), árboc, vitorlarúd, zászlórúd, 2 vitorlatartó pálca, 2 mandarinfa.
- **Fülbevaló-panelek (M15–M19):** vitorla rúddal, térkép két tekerccsel.
- **Polc és tárgyak (M22–M27):** 2 polcfél, 3 gyűrűkúp, tálca, kincsesláda (test és fedél).
- **Kampók (H01–H06):** fekete PETG Matte, 4 fal, 40% kitöltés, az oldalukon fekve nyomtatva.

## Nyomtatás: 4 tálca

A fájlok az `out/talcak/` mappában vannak, Bambu Studióban megnyithatók.

| Tálca | Fájl | Anyag / réteg |
|---|---|---|
| 1 | `1_hajotest_panelek_PLA.3mf` | PLA Matte, 0,2 mm, texturált PEI |
| 2 | `2_polc_targyak_PLA.3mf` | PLA Matte, 0,2 mm; a polcok 4 fallal |
| 3 | `3_finom_012mm_PLA.3mf` | PLA Matte, 0,12 mm; a kosfejhez fa-támasz (tree support) |
| 4 | `4_kampok_PETG_fekete.3mf` | PETG Matte fekete, 0,2 mm, ragasztóstift a lapra |

Kb. 570 g PLA és 12 g PETG kell hozzá. Becsült nyomtatási idő: kb. 20–24 óra. Ez csak becslés, mert még nincs felszeletelve.

## Anyaglista

- 6 mm-es nyír rétegelt lemez, 450×300 mm. A barkácsáruházban méretre vágják, a sarkokat R15-re csiszolod vagy fűrészeled.
- **42 db 3,0×12 mm-es süllyesztett fejű, A2 rozsdamentes facsavar.**
- 3 db Ø3×16 mm-es csap a két polcfél közé, plusz 2 db a hajótest két feléhez. Lehet Ø3-as fapálca vagy 1,75 mm-es filamentből 2 szál.
- 2 komponensű epoxi ragasztó.
- Akril festékek, alapozó, vizes bázisú **poliuretán matt lakk**.
- 3M VHB vagy Tesa Powerbond kétoldalú ragasztó a csempéhez (lásd lent).
- 1 mm-es pamut- vagy jutazsinór a kötélzethez (két szál az orrtól és a tattól az árbockosárig).
- Szilikon csúszásgátló pöttyök a gyűrűkúpok alá.

## Elkészítés

1. **Fúrás:** nyomtasd ki a `sablon_falap_1to1.pdf`-et tényleges méretben (100%), és mérd le a 100 mm-es vonalzót. Ragaszd össze, és rögzítsd a lapra. A 42 piros + jelnél fúrj elölről **Ø3,5 mm-es** lyukat, majd hátul süllyesztőfúróval mélyítsd, hogy a csavarfej a hátoldallal egy síkban legyen. Ez fontos, mert a hátoldalt ragasztod a csempére.
2. **Festés:** csiszold át a lapot (P180, majd P240), és alapozd le. Az ég és a tenger színátmenete a horizont vonaláig (y = 122) tart, a tengerre fehér habos hullámok kerülnek a látványterv szerint. A hajó helyét elég kékre festeni, azt a relief eltakarja. Végül 2–3 réteg PU lakk mindenhova: a hátoldalra, a szélekre és a furatokba is.
3. **Nyomtatott részek festése:** a hajótest barna, a kosfej fehér, a szarvak sárgák. A vitorlára a `sablon_vitorla_stencil.pdf` alapján fested a szalmakalapos koponyát, a térképre iránytűt és piros szaggatott útvonalat. Ezekre is PU lakk kerül. A **kampókat ne fesd le**, azok feketén maradnak.
4. **Összeszerelés:** a két hajótestfelet csapokkal és epoxival ragaszd össze, a két polcfelet ugyanígy. Ezután minden elemet **hátulról csavarozz fel** a falapra. Az árboc, a vitorlarúd, a vitorla és a zászló epoxival kerül a helyére. Végül kösd fel a zsinórokat.
5. **Felragasztás a csempére:** zsírtalanítsd a csempét izopropil-alkohollal. A hátoldalra egyenletesen ossz el **legalább 8 db 10 cm-es VHB csíkot**, ez kb. 150 cm² felület. A szalag ne kerüljön fuga fölé. Ragasztás után 30 másodpercig erősen nyomd a falhoz, és 24 óráig ne akassz rá semmit. A teljes súly kb. 0,55 kg (falap) + 0,6 kg (nyomtatott részek) + az ékszerek.

## Őszintén

- A **hosszú nyakláncok a fülbevaló-panelek előtt lógnak**. A kampók 30 mm-re állnak ki, így a lánc nem akad bele a fülbevalókba, de a panelek egy részét eltakarja. A rövidebb láncok mutatnak itt a legjobban.
- A **polc teljes terhelése a csempére ragasztott falapra jut**. Ékszerekkel ez rendben van, de nehéz tárgyat (például parfümöt) ne tegyen rá.
- **Fürdőszobában:** a zuhanytól legalább 1–1,5 m-re kerüljön, ne radiátor fölé, és minden fa- és PLA-felületet zárj le PU lakkal.
- Nyomtatni és szeletelni még nem próbáltam, a CAD-ellenőrzésen ment át: nincs ütközés, és egyik alkatrész sem lóg ki a lapról.

## CAD

```
python build_fa.py          # STL + STEP + parts.csv + screws.json (kb. 3 perc)
python plates_fa.py         # 4 tálca 3MF
python templates_fa.py      # falap-sablon + vitorla-stencil PDF
python export_viewer_fa.py <mappa>   # GLB + meta a 3D látványtervhez
```
A paraméterek a `params_fa.py`-ban vannak. A hajó a `../merry/merry.py` modellből készül, kicsinyítve.
