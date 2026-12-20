# Thousand Sunny ékszertartó – Gyártási terv

> Saját, kézzel készített rajongói ajándék (nem kereskedelmi célra).
> Minden méret mm-ben. A koordináták: **X** balról jobbra, **Y** alulról felfelé,
> **Z** a hátlap festett előlapjától a néző felé (Z = 0 = festett felület).
> Az összes méret egy helyen van: [`cad/params.py`](../cad/params.py).

![Látványterv szemből](renders/front.png)

| Ferdén | Oldalról (rétegmélységek) |
|---|---|
| ![](renders/angle.png) | ![](renders/side.png) |
| ![](renders/lion.png) | ![](renders/shelf.png) |

Interaktív 3D változat (forgatható, alkatrész-nevek egér alatt): [`latvanyterv_3d.html`](latvanyterv_3d.html) – töltsd le, és nyisd meg böngészőben.

---

## 0. Időzítés – őszintén

Ma december 20. van, a Szenteste december 24. Ez **kb. 3,5 nap**, és a projektben
~30–40 óra nyomtatás + 3 nap festés/száradás van. Szűk, de tartható, ha:

* a nyomtató **folyamatosan megy** (éjjel is), a legnagyobb darabokkal kezdve;
* a hajótest 0,24 mm-es rétegekkel készül (úgyis alapozva és csiszolva lesz);
* a festés **egymással párhuzamosan** halad a nyomtatással (a hátlap az első napon kész).

Ha csúszik: B-terv a 7. fejezetben (mi hagyható el minőségromlás nélkül).

---

## 1. Kompozíció és rétegek

A tárgy **félplasztika (relief)**: minden elem hátoldala sík, és a festett hátlapra
ragasztva/hátulról csavarozva ül. A mélység rétegekből jön, ettől „prémium” és nem
„3D-nyomtatott játék” hatású.

| Réteg (Z) | Elemek |
|---|---|
| −9 … 0 | Hátlap, 9 mm nyír rétegelt, festett ég + tenger |
| 0 … 14 | Hullámsáv (3 csempe), árboc-nyereg, kabin |
| 0 … 18 | Fülbevaló-vitorla és térkép (14 mm-es távtartón → hely a fülbevaló-hátaknak) |
| 0 … 40 | Hajótest (félplasztika, 38 mm + díszek), árbockosár |
| 16 / 29 | Főárboc Ø14 (Z=16), nyaklánc-rúd Ø12 (Z=29, az árboc előtt) |
| 37 … 54 | Domború nagyvitorla a Jolly Rogerrel |
| 40 … 86 | Oroszlán-figura: nyak/távtartó → hátsó sörény → első sörény → arc |
| 0 … 75 | Tölgy/bükk polc, rajta gyűrűkúpok, tálca, kincsesláda |

**Teljes befoglaló méret:** 550 × 450 mm, falitól ~86 mm mély (a polc 75 mm). Becsült tömeg ~2,3 kg.

### Funkcionális zónák (úgy elrendezve, hogy egymást ne zavarják)

* **Nyakláncok – 6 kampó** a nagyvitorla két oldalán, a rúd „karjain” (X = 176 / 203 / 230 és 370 / 397 / 424, 27 mm osztás). A vitorla közepe (Jolly Roger) és az oroszlán **szabadon marad**. A kampók ~10 mm-re előre állnak a rúdból → a láncok a vitorla és a hajótest **előtt** lógnak, nem dörzsölik a festést. Egy 45 cm-es lánc duplán ~22 cm-t lóg (a hajótest vonaláig).
* **Fülbevalók – 38 pár** két felületen: bal elővitorla (24 pár) és jobb oldalt „Nami tengeri térképe” tekercs (14 pár). Furatpárok: Ø2,0 mm, a pár két furata 7 mm-re, a párok 20 mm-re, a sorok 16 mm-re. Mögöttük 14 mm szabad hely a bedugós fülbevalók stoppereinek.
* **Gyűrűk:** 3 kúp (alap Ø30, magasság 50).
* **Karkötők / apróságok:** tálca (102 × 48 × 14) és nyitott kincsesláda (62 × 38 × 34).

A gyűrűkúpok felett **nincs semmi kiugró** (a hullámsáv csak 14 mm mély), így a gyűrű felfelé könnyen lehúzható.

### Hűség az animéhez

A modell stilizált: narancs hajótest, sörényes „nap-oroszlán” orrfigura, megfigyelő-kupolás árbockosár, Szalmakalapos Jolly Roger a nagyvitorlán és a zászlón. **Szándékos művészi szabadság:** a két fülbevaló-felület (elővitorla, térkép-tekercs) – a valódi hajón nincsenek ilyen helyen, de a kompozíciót kiegyensúlyozzák. Festés előtt érdemes 3–4 anime-képernyőképet kitenni magad elé (oroszlánarc, a hajótest csíkjai, kupola színei), és a színeket azokhoz igazítani – a modell geometriája ezt mind megengedi.

---

## 2. Pontos méretek (fő elemek)

| Elem | Hely (X, Y) | Méret |
|---|---|---|
| Hátlap | 0–550, 0–450 | 9 mm, felhős kontúr ([DXF](hatlap_kontur.dxf) / [SVG](hatlap_kontur.svg)) |
| Horizont (festés) | Y = 140 | |
| Hajótest | X 148–470, Y 104–258 | mélység 38, fedélzet Y 205, korlát Y 216-ig |
| Hajótest illesztés | X = 300 | az árboc pont eltakarja |
| Főárboc | X 300, Y 190–392 | Ø14 bükk, **202 mm** hosszú |
| Nyaklánc-rúd | X 145–455, Y 362 | Ø12 bükk, **310 mm** |
| Árbockosár | Y 378–422 | Ø48 |
| Zászló | Y 422–442 | 36 × 20, Ø3 sárgaréz rúdon |
| Nagyvitorla | X 230–370, Y 232–352 | domborulat 14 mm |
| Oroszlán | középpont (102, 172) | sörény Ø132, arc Ø66 |
| Elővitorla (fülbevaló) | X 28–132, Y 238–346 | |
| Térkép (fülbevaló) | X 463–530, Y 274–392 | |
| Polc | X 140–540, felső él Y 40 | 400 × 75 × 18, tölgy/bükk |
| Gyűrűkúpok | X 300 / 340 / 380 | |

---

## 3. Fa ↔ nyomtatott felosztás

**Fából** (amit fából jobb): a hátlap (merevség, csavartartás), a **polc** (valódi fa = prémium érzet), a **főárboc és a nyaklánc-rúd** (Ø14 / Ø12 bükk pálca: erős, egyenes, a kampók jól megfognak benne), 2 db Ø6 pálca a vitorla rejtett tartásához.

**Nyomtatva** (minden, aminek forma kell): 30 alkatrész, egyik sem nagyobb 172 × 155 mm-nél → bármilyen sorrendben elfér a P1S tálcáján.

### Nyomtatható alkatrészek – [`cad/out/stl/`](../cad/out/stl)

Az STL-ek már **nyomtatási helyzetben** vannak, egyből betölthetők Bambu Studióba.
A STEP-ek (összeszerelt helyzetben, szerkesztéshez): [`cad/out/step_osszes.zip`](../cad/out/step_osszes.zip). Teljes lista: [`cad/out/parts.csv`](../cad/out/parts.csv).

| ID | Alkatrész | db | Anyag | Nyomtatás |
|---|---|---|---|---|
| P01 | Hajótest – orr-fél | 1 | PLA | hátlappal lefelé; 0,24 mm, 2 fal, 10% gyroid |
| P02 | Hajótest – tat-fél | 1 | PLA | mint fent |
| P03 | Tatkabin | 1 | PLA | hátlappal lefelé |
| P04 | Árbockosár | 1 | PLA | hátlappal lefelé, 0,12 mm |
| P05a–d | Zászló (fekete/fehér/sárga/piros) | 1 | PLA AMS | **egy objektum 4 részként** betöltve, színenként hozzárendelve |
| P06 | Árboc-nyereg | 1 | PETG | 4 fal, 30% |
| P07 | Árboc–rúd kereszt alap | 1 | PETG | 4 fal, 40% – teherviselő |
| P08 | Kötél-X sapka | 1 | PLA | |
| P09, P10 | Rúdvég-blokk bal/jobb | 2 | PETG | 4 fal, 40% – teherviselő |
| P11 | Nagyvitorla | 1 | PLA fehér | hátlappal lefelé, 0,12 mm (sima domborulat) |
| P12 | Oroszlán nyak | 1 | PLA | |
| P13 / P14 | Hátsó / első sörény | 1+1 | PLA narancs | |
| P15 | Oroszlán arc | 1 | PLA sárga | 0,12 mm; fa-támasz csak ha a szeletelő jelez |
| P16 | Elővitorla (fülbevaló) | 1 | PLA fehér | **előlappal lefelé texturált PEI-n** → vászon-szerű felület |
| P17 | Térkép (fülbevaló) | 1 | PLA bézs | előlappal lefelé texturált PEI-n |
| P18–P20 | Elővitorla-rúd, 2 térkép-tekercs | 3 | PLA | fekve (alul 0,8 mm lapolás) |
| P21–P23 | Hullámsáv 3 csempe | 3 | PLA | hátlappal lefelé |
| P24 | Gyűrűkúp | **3** | PLA | talppal lefelé, 0,12 mm |
| P25 | Tálca | 1 | PLA | |
| P26 / P27 | Kincsesláda test / fedél | 1+1 | PLA | a fedél tömör, lapos oldalán |

Becsült nyomtatott tömeg: **0,9–1,3 kg** (a hajótest dominál). Becsült nyomtatási idő: **30–40 óra** összesen (a két hajótest-fél ~8–10 óra/db 0,24 mm-en).

**Javasolt sorrend:** P02 → P01 (éjjel) · P11, P15, P13, P14 · P21–P23 · P16, P17 · a többi apró elem csoportosítva egy-egy tálcára.

---

## 4. Szerkezet és rögzítés

```
          FAL
  ┌─────────────────┐
  │  francia léc    │  ← 2 db 45°-os léc (18 mm fenyő), a fali fél 2 tipliben
  │  (rejtett)      │
  ├─────────────────┤
  │  HÁTLAP 9 mm    │  ← alul 18 mm-es távtartó léc → a tábla párhuzamosan "lebeg"
  └─────────────────┘     (18 mm árnyékrés, opcionálisan meleg LED-csík mögé)
     ↑ minden nyomtatott elem HÁTULRÓL csavarozva + ragasztva
```

* **Csavarozás hátulról:** minden falra kerülő alkatrész hátoldalán Ø2,8 mm-es előfurat van (12 mm mély). A hátlapon a [1:1 sablon](sablon_hatlap_1to1.pdf) piros keresztjeinél Ø4-es furat, hátul süllyesztve, és 3,5 × 16 mm-es (vékonyabb részeknél 3,5 × 12) facsavar. Ragasztás: a nagy felületeken 2K epoxi vagy montázsragasztó, apróknál vastag CA (pillanatragasztó) aktivátorral. Elölről egyetlen csavarfej sem látszik.
* **Nyaklánc-rúd:** három ponton fekszik (bal és jobb rúdvég-blokk + középen az árboc-kereszt), mindhárom PETG, hátulról 2-2 csavarral → a láncok húzását a hátlap viszi, nem a ragasztás. A rúd a blokkokba ragasztva, középen a kötél-X sapka (P08) fogja le elölről.
* **Főárboc:** alul a fedélzeti fészekben (20 mm), középen a nyeregben (P06, a vitorla mögött), fent a kereszt és az árbockosár fészke tartja. Epoxival.
* **Nagyvitorla:** 2 db Ø6 bükk pálca (48 mm) a vitorla hátának vakfuratában (6 mm) és a hátlap 5 mm-es vakfuratában – rejtett, stabil, a vitorla nem a rúdon lóg.
* **Hajótest-fél illesztése:** 2 db Ø3 × 16 mm csap (fa vagy fém, vagy 3 mm-es filamentdarab) + epoxi. A varratot kitöltés után csiszold el; az árboc amúgy is pont rajta áll.
* **Polc:** 3 db 4 × 40 mm-es csavar hátulról a hátlapon át a polc hátsó élébe + faragasztó (zöld x a sablonon). Terhelése < 0,5 kg, bőven elég.
* **Kötélzet:** 2 db 1 mm-es pamut/juta zsinór (orr → árbockosár, tat → árbockosár), Ø1,5 mm-es furatba CA-val – ettől „hajó” lesz és nem dísztárgy.
* **Falra:** a francia léc miatt egy mozdulattal fel-/leemelhető (festésnél, porolásnál hasznos), és vízszintbe igazítja magát.

**Nyakláncok összeakadása ellen:** 27 mm osztás, a kampók ~10 mm-re előre állnak, váltakozva rövid/hosszú lánc javasolt (pl. bal oldalon 3 rövid, jobb oldalon a hosszabbak). Ha kell, a kampók furata a sablon szerint előre jelölve van – utólag egy-egy kampóval bővíthető (max. 8).

---

## 5. Anyag- és beszerzési lista

**Fa és vasáru**

| Tétel | Méret / db | Megjegyzés |
|---|---|---|
| Nyír rétegelt lemez | 9 mm, 600 × 500 (1 tábla) | barkácsáruházban méretre vágatható |
| Tölgy vagy bükk léc (polc) | 18 × 80 × 400 | bútorlap is jó, élét R3-mal lekerekítve |
| Bükk pálca | Ø14 × 1 m, Ø12 × 1 m, Ø6 × 1 m | árboc 202, rúd 310, vitorlatartó 2 × 48 |
| Fenyőléc (francia léc + távtartó) | 18 × 45 × 900 | 45°-ban hosszában elfűrészelve |
| Sárgaréz rúd | Ø3 × 50 | zászlórúd (vagy festett fa nyárs) |
| Sárgaréz csavaros kampó | 6–8 db, ~15–20 mm | „menetes akasztó / kampó” aranyszínben |
| Facsavar | 3,5 × 12 és 3,5 × 16 (~40 db), 4 × 40 (3 db), 4,5 × 40 fali + tipli (2 db) | |
| Csap | Ø3 × 16, 2 db | |
| Filc-korongok | Ø24 × 3 db | gyűrűkúpok alá |
| Velúr/flock fólia vagy filc | kb. 15 × 15 cm | tálca és láda bélése |
| Pamut/juta zsinór | 1 mm, 1 m | kötélzet |
| (opcionális) USB-s COB LED-csík | 2700 K, 1,5 m | hátsó „halo” fény |

**Felületkezelés**

| Tétel | Mire |
|---|---|
| Filler spray-alapozó (szürke, pl. Tamiya Surface Primer / Motip Füller) | nyomtatott részek |
| Fa-alapozó / akril gesso | hátlap |
| Csiszolópapír P120, P240, P400 (+ vizes P600) | |
| Kétkomponensű tapasz vagy autós finomtapasz | varratok, rétegvonalak |
| Akrilfestékek (pl. Vallejo / Pebeo / Amsterdam): narancs, sárga, okker, piros, fehér, fekete, ultramarin, ftalokék, égkék, barna, arany (metál) | |
| Ecsetek: 2 lapos (10–20 mm), 3 kerek (0/2/4), 1 szivacsecset | |
| Maszkolószalag (Tamiya 6 és 10 mm) + vinil maszkfólia | csíkok, Jolly Roger |
| Vizes bázisú lakk, **matt vagy selyemfényű** (pl. Vallejo Polyurethane Varnish) | végső védelem |
| Faolaj vagy -viasz | polc (natúr fa) |
| 2K epoxi (5 perces) + vastag CA + aktivátor | ragasztás |

---

## 6. Felület és festés – hogy ne „nyomtatott” hatású legyen

A különbséget a **felület-előkészítés** adja, nem a festés.

### 6.1 Nyomtatott részek
1. **Nyomtatás okosan:** látható felületek felfelé vagy a texturált lapra; vitorla és arc 0,12 mm; „seam” (varrat) beállítás: *Back* vagy *Aligned* a hátoldalra. Fuzzy skin **ne**.
2. **Durva csiszolás P120–P240** a rétegvonalakon (a hajótest íves részén). Nem kell tükörsima.
3. **Varratok, illesztések:** a hajótest-fél, a sörény-rétegek közé tapasz → csiszolás.
4. **Filler spray 2–3 vékony rétegben**, rétegenként 20 perc. Száradás után P400 → a maradék rétegvonalak eltűnnek. Ezt **kétszer** érdemes megismételni a hajótesten és a vitorlán.
5. **Alapszín:** a végső színnél világosabb alap (fehér/krém) → a narancs és a sárga élénk lesz.
6. **Akril festés vékony rétegekben** (2–3 réteg, hígítva tejszín-sűrűségűre). Narancs hajótest okker árnyalattal a hajótest alján, piros csík maszkolószalaggal, arany ablakperemek.
7. **Mélységet adó trükkök** (ettől lesz „prémium”):
   * **Bemosás (wash):** hígított barna/fekete akril a mélyedésekbe (ablakok, korlát, sörényhegyek, kabin), majd a felületről letörölve.
   * **Szárazecsetelés (drybrush):** világos szín az éleken (sörény, hullámfodrok, korlát).
   * **Fa-hatás** az árbocon/rúdon: bükk pácolva (dió) + szárazecsetelt világos barna.
8. **Jolly Roger a vitorlán:** a [stencil-sablont](sablon_vitorla_stencil.pdf) vinil-maszkfóliára vágva (vagy indigóval átrajzolva). Kerek ecsettel, fekete kontúr a legvégén 0-s ecsettel. A zászló AMS-sel többszínűre nyomtatható, ott nincs festés.
9. **Lakk:** 2 vékony réteg matt/selyemfényű. A **láncok és fülbevalók érintkezési pontjainál** (rúd, panelek felülete) 3. réteg – a fém nem koptatja le a festéket.

### 6.2 Hátlap
1. Kontúr kivágása dekopír- vagy szúrófűrésszel (finom, „clean cut” lap), élek P120 → P240, **éleken R2 lekerekítés**.
2. Gesso/alapozó 2 réteg, köztük P240. A **széle sötét fa-barna** (vagy natúr fa lakkozva) – ez kereteli a képet.
3. **Ég:** felülről lefelé átmenet sötétkékből (ultramarin + kevés fekete) világos égkékbe a horizontig (Y = 140) – nedves-a-nedvesbe, széles ecsettel vagy szivaccsal.
4. **Tenger:** horizont alatt mélykék → sötét ftalokék lefelé, rá vékony világos hullámvonalak.
5. **Felhők** a szabadon maradó helyeken (bal felső, jobb felső, jobb oldal közepe, a zászló mellett): fehér + nagyon világos szürkéskék árnyék alul, „anime” stílusban lapos foltokkal.
6. A [sablonon](sablon_hatlap_1to1.pdf) kék szaggatott vonalak jelzik, mit takar el alkatrész – oda nem kell részletes festés.
7. Lakk 1 réteg, utána a felragasztás.

---

## 7. Ütemterv (dec. 20 este → dec. 24)

| Nap | Nyomtató | Kézi munka |
|---|---|---|
| **Dec. 20 (este/éjjel)** | P02 hajótest tat-fél | anyagbeszerzési lista, sablon kinyomtatása (100%!) |
| **Dec. 21** | P01, majd P11 + P15, éjjel P13+P14+P21 | hátlap kivágása, csiszolás, gesso; polc vágása, olajozás; hajótest csiszolás |
| **Dec. 22** | P22, P23, P16, P17, apró elemek | hátlap ég+tenger+felhők; nyomtatott részek tapasz + filler ×2 |
| **Dec. 23** | (tartalék) zászló AMS, kúpok, láda | festés: hajótest, oroszlán, vitorla, kupola; bemosás; lakk |
| **Dec. 24 délelőtt** | – | összeszerelés hátlap-sorrendben, kampók, kötélzet, filc, fali léc |

**Összeszerelési sorrend:** hullámsáv → kabin → hajótest → árboc-nyereg + árboc → árbockosár → kereszt-alap + rúdvég-blokkok → rúd → kötél-X sapka → vitorla (pálcákkal) → fülbevaló-felületek + rudak → oroszlán (nyak → sörények → arc) → zászló → kötélzet → kampók → polc → polc tárgyai.

**B-terv, ha fogy az idő** (ebben a sorrendben hagyható el/egyszerűsíthető, a látvány alig sérül): kötélzet → térkép-mintázat helyett egyszínű pergamen → a hullámsáv helyett csak festett hullámok → a kincsesláda helyett csak a tálca. A hajótest, oroszlán, vitorla és a nyakláncrúd a „lelke”, azokat érdemes elsőként befejezni.

---

## 8. A CAD modell használata

```bash
pip install cadquery shapely trimesh matplotlib
cd cad
python build.py          # STL (nyomtatási helyzet) + STEP + ütközésvizsgálat  (~2-3 perc)
python check_outline.py  # minden alkatrész a hátlapon belül van-e
python templates.py      # 1:1 PDF sablonok + DXF/SVG kontúr
```

* `params.py` – minden méret (hátlap, árbocok, kampók helye, furatok osztása, panelek…). Pl. több fülbevaló-hely: `EAR_ROW_PITCH`, kisebb domborulat: `SAIL_BILLOW`.
* `sunny.py` – az alkatrészek parametrikus modellje (CadQuery).
* `build.py` – exportálás + **ütközésvizsgálat** minden alkatrészpárra. A jelenlegi állapotban csak a szándékos átfedések maradnak (kampók a rúdban, vitorlatartó pálcák a hátlap furatában).
* A STEP-ek Fusion 360 / FreeCAD / Onshape-be importálva tovább finomíthatók (pl. organikusabb oroszlán-arc szobrászprogramban – a csatlakozó felületek, Z-síkok maradjanak).
