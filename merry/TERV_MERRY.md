# Going Merry ékszertartó – Gyártási terv

> Saját, kézzel készített rajongói ajándék (nem kereskedelmi célra).
> A Thousand Sunny-változat (`../docs/TERV.md`) mellett ez a **Going Merry** változat,
> ahol **a hátlap is nyomtatott: két fél, mindkettő ≤ 248 × 248 mm → 2 db P1S tálca**.

![Látványterv szemből](renders/front.png)

| Ferdén | Oldalról | Hátulról |
|---|---|---|
| ![](renders/angle.png) | ![](renders/side.png) | ![](renders/back.png) |
| ![](renders/sheep.png) | ![](renders/shelf.png) | ![](renders/front_nj.png) |

Interaktív 3D: [`latvanyterv_3d.html`](latvanyterv_3d.html) (letöltés után böngészőben).

---

## 1. Mi változott a Sunnyhoz képest

| | Sunny | **Merry** |
|---|---|---|
| Befoglaló méret | 550 × 450 mm | **496 × 248 mm**, faltól ~66 mm |
| Hátlap | 9 mm rétegelt, kézzel festve | **nyomtatott, 2 fél**, AMS-sel többszínű előlap (ég, tenger, felhők, hullámcsíkok) → **nem kell festeni** |
| Rögzítés | csavar a rétegelt lemezen át | a hátlapban **előre kinyomtatott** csavarfuratok, minden alkatrésznek a saját helyén |
| Falra | francia léc | 2 **beépített kulcslyuk** a hátoldali bordákban (2 csavarra akasztható) |
| Orrfigura | oroszlán | **fehér kos/bárányfej csigaszarvakkal** |
| Polc | 1 hosszú fa polc | 2 kis **nyomtatott polc** a két alsó sarokban |
| Fa elem | hátlap, polc, rudak | csak 3 bükk pálca (Ø12 árboc, Ø10 rúd, Ø5 vitorlatartó) |

A két fél illesztése **X = 248 mm-nél, pontosan az árboc vonalában** van: alulról felfelé a hullámsáv, a hajótest, a vitorla, az árboc-kereszt, az árbockosár és a zászló takarja.

---

## 2. Elrendezés és méretek

| Elem | Hely (X, Y) mm | Méret |
|---|---|---|
| Hátlap | 0–496 × 0–248 | 4 mm előlap + 8 mm bordázat = 12 mm |
| Horizont | Y = 78 | AMS-színhatár |
| Hajótest | X 122–386, Y 37–152 | félplasztika 30 mm mély, X 248-nál kettévágva |
| Főárboc | X 248, Y 88–216 | Ø12 bükk, **128 mm** |
| Nyaklánc-rúd | X 104–392, Y 192 | Ø10 bükk, **288 mm** |
| Nagyvitorla | X 188–308, Y 118–184 | domborulat 10 mm |
| Árbockosár + zászló | Y 206–246 | |
| Kosfej | középpont (92, 124) | fej Ø38, szarvakkal ~80 mm széles |
| Bal fülbevaló-vitorla | X 14–96, Y 146–226 | |
| Jobb fülbevaló-térkép | X 402–480, Y 150–222 | |
| Bal polc (gyűrűk) | X 8–118, felső él Y 14 | mélység 55 |
| Jobb polc (tálca + láda) | X 378–488 | mélység 55 |

### Funkciók
* **6 nyakláncakasztó** a rúd két karján (X 134 / 159 / 184 és 312 / 337 / 362, 25 mm osztás). A vitorla és a kosfej szabadon marad.
  ⚠️ Kisebb lett a tábla: egy 45 cm-es, duplán lógó lánc (~22 cm) **a tábla alja alá is lelóghat**. Úgy tedd fel, hogy alatta legalább 15 cm szabad fal legyen (pl. komód fölé 25–30 cm-rel).
* **Fülbevalók – 32 pár** (bal vitorla 20, jobb térkép 12 pár; Ø2 mm furatpárok, 7 mm-es pártávolság, 19 mm-es osztás, 15 mm-es sorok, mögöttük 12 mm hely a stopperoknak).
* **3 gyűrűkúp** a bal polcon, **tálca és nyitott kincsesláda** a jobb polcon.

---

## 3. Alkatrészek – [`out/stl/`](out/stl)

Az STL-ek **nyomtatási helyzetben** vannak. STEP (összeszerelt helyzetben): [`out/step_osszes.zip`](out/step_osszes.zip). Teljes lista méretekkel, tömeggel: [`out/parts.csv`](out/parts.csv).

### Hátlap (2 tálca) – AMS
Mindkét félhez 4 STL tartozik: `BL_main`, `BL_sky`, `BL_white`, `BL_light` (és ugyanez `BR_…`).
Bambu Studióban: **mind a 4-et egyszerre jelöld ki → „Igen”, ha egy objektumként (több részből) akarja betölteni**, majd részenként rendeld hozzá a filamentet:

| AMS-hely | Szín | Rész |
|---|---|---|
| 1 | sötét tengerkék (pl. Bambu PLA Matte *Marine Blue*) | `main` – a teljes alaptest + a tenger |
| 2 | égkék (pl. *Sky Blue* / *Ice Blue*) | `sky` |
| 3 | fehér (*Ivory White* / *Jade White*) | `white` – felhők, horizont |
| 4 | világoskék (*Ice Blue* / *Light Blue*) | `light` – hullámcsíkok |

* **Előlappal lefelé**, texturált PEI-lapon: a látható felület finom, vászon-szerű textúrát kap, és a bordák felfelé nőnek → **nem kell alátámasztás**.
* A színek csak az első 3 rétegben (0,6 mm) váltakoznak → kevés öblítés.
* 0,2 mm réteg, 3 fal, 15% gyroid. Egy fél kb. 6–8 óra, ~220–260 g.
* Ha a nyomtató peremet (brim) szeretne: ne kérj, 248 mm-nél már szűk a tálca; inkább ragasztóstift.

### Többi nyomtatott alkatrész

| ID | Alkatrész | db | Anyag/szín | Megjegyzés |
|---|---|---|---|---|
| M01/M02 | Hajótest orr-/tat-fél | 1+1 | PLA fa-barna (*Matte Latte Brown*) | hátlappal lefelé, 2 fal, 10% |
| M03 | Árbockosár | 1 | PLA barna | 0,12 mm |
| M04a–d | Zászló (fekete/fehér/sárga/piros) | 1 | PLA AMS | egy objektum 4 részként |
| M05 | Árboc-nyereg | 1 | PETG | |
| M06 | Árboc–rúd kereszt alap | 1 | PETG | **teherviselő**: 4 fal, 40% |
| M07 | Kötél-X sapka | 1 | PLA | |
| M08/M09 | Rúdvég-blokkok | 2 | PETG | **teherviselő**: 4 fal, 40% |
| M10 | Nagyvitorla | 1 | PLA fehér | 0,12 mm; Jolly Roger [stencillel](sablon_vitorla_stencil.pdf) festve |
| M11 | Kos nyak/távtartó | 1 | PLA fehér | |
| M12 | Kosfej | 1 | PLA fehér | 0,12 mm, fa-támasz a pofa alá, ha a szeletelő jelez |
| M13/M14 | Szarvak | 2 | PLA sárgásbarna (*Matte Desert Tan*) | a fej oldalába ragasztva (kissé belemélyed – szándékos) |
| M15 | Bal fülbevaló-vitorla | 1 | PLA fehér | előlappal lefelé, texturált PEI |
| M16 | Jobb fülbevaló-térkép | 1 | PLA bézs | előlappal lefelé, texturált PEI |
| M17–M19 | Vitorlarúd, 2 térkép-tekercs | 3 | PLA | fekve |
| M20/M21 | Hullámsáv bal/jobb | 2 | PLA kék | habfodrok fehérre festve (vagy AMS-sel: a legfelső 2 mm fehér) |
| M22/M23 | Polc bal/jobb | 2 | PLA/PETG fa-barna | polclappal lefelé |
| M24 | Gyűrűkúp | **3** | PLA krém | |
| M25 | Tálca | 1 | PLA | belül velúr |
| M26/M27 | Kincsesláda test/fedél | 1+1 | PLA | fedél lapos oldalán |

Ha a filamentek színe már a végső szín (barna hajótest, fehér kos, sárgásbarna szarv), **a festés lerövidül bemosásra + szárazecsetelésre + lakkra** (6. pont) – ez a karácsonyi határidő miatt fontos.

---

## 4. Szerkezet

* **A két hátlap-fél összeillesztése:** a varrat mentén mindkét félen 7 mm széles varrat-borda van 4 db Ø3 mm-es csapfurattal (Y 40/100/160/215). → 4 db Ø3 × 16 mm csap (fém/fa, vagy filamentdarab) + **2K epoxi** a teljes varrat-felületen. Szorítsd össze egy sík asztalon, előlappal lefelé, 1 órára. A varratot elölről takarják az alkatrészek.
* **Minden alkatrész hátulról csavarozva:** a hátlap furatai (Ø3,4) pontosan az alkatrészek előfuratai (Ø2,5) alatt vannak, a csavarfejek a bordák közti zsebekbe esnek. **3 × 12 mm-es** facsavar/lemezcsavar (a vékony panel-lábaknál 3 × 10), + CA vagy epoxi a felületen.
* **Nyaklánc-rúd:** 3 alátámasztás (2 rúdvég-blokk + az árboc-kereszt), mindhárom PETG és 2-2 csavarral rögzítve.
* **Árboc:** alul a fedélzeti fészek, középen a nyereg (a vitorla mögött), fent a kereszt és az árbockosár.
* **Vitorla:** 2 db Ø5 × 47 mm bükk pálca a vitorla vakfuratában és a hátlap furatában (epoxi).
* **Polcok:** a függőleges hátsó peremük 2-2 csavarral a hátlapra; alatta 2 merevítő borda.
* **Falra:** 2 db kulcslyuk a hátoldalon (X 124 és 372, Y 196 – **248 mm** távolság). A falba 2 db 4 × 35 csavar + tipli, a fejük 5 mm-re álljon ki. Becsült össztömeg ~0,9–1,1 kg.
* **Kötélzet:** 2 db 1 mm-es pamutzsinór (orr → árbockosár, tat → árbockosár), Ø1,5 mm-es furatokba CA-val.

---

## 5. Beszerzési lista

| Tétel | Mennyiség |
|---|---|
| Bükk pálca Ø12, Ø10, Ø5 | 1-1 db (50 cm elég mindegyikből) |
| Sárgaréz rúd Ø3 (zászlórúd) | 40 mm |
| Sárgaréz csavaros kampó ~12–15 mm | 6–8 db |
| Facsavar 3 × 12 és 3 × 10 | ~35 db |
| Fali csavar 4 × 35 + tipli | 2 db |
| Csap Ø3 × 16 | 6 db (4 a hátlaphoz, 2 a hajótesthez) |
| Filc-korong Ø20 | 3 db |
| Velúr/flock | kis darab |
| Pamut/juta zsinór 1 mm | 1 m |
| 2K epoxi (5 perces), vastag CA + aktivátor | |
| Filler spray, csiszolópapír P240/P400 | |
| Akril: fehér, fekete, barna, sötétbarna, okker, piros, sárga, arany | |
| Matt vizes lakk | |
| **Filament**: sötét tengerkék ~0,4 kg, égkék ~0,1 kg, fehér ~0,25 kg, világoskék ~50 g, fa-barna ~0,35 kg, PETG ~50 g, bézs/sárgásbarna ~60 g, fekete/piros/sárga maradék | |

---

## 6. Felület és festés

1. **Hátlap:** nincs festés. A textúrás nyomtatott előlap matt lakk nélkül is szép; a varratot ne tapaszold (nem látszik).
2. **Hajótest:** csiszolás P240-nel a hosszanti hornyok mentén → filler spray → P400. Ha barna filamentből nyomtattad: csak **sötétbarna bemosás** a deszkahornyokba, majd szárazecsetelés világos okkerrel az éleken. A korlát és a párkány fehér, az ágyúnyílások fekete belsővel, a tat ablakai sötétkékek.
3. **Kosfej:** fehér, a szemek fekete gyöngyszerű pontok (0-s ecset, egy fehér csillanással), az orrlyukak barnák, enyhe szürke-barna bemosás a pofa és a fej közé. A szarvak sárgásbarnák, a csigavonalak mélyén barna bemosással.
4. **Vitorla:** fehér, Jolly Roger a [1:1 stencillel](sablon_vitorla_stencil.pdf), fekete kontúr a végén.
5. **Hullámok:** a habfodrok tetejére fehér, szárazecsettel.
6. **Lakk:** matt, 2 réteg; a rúdon és a panelek előlapján 3 réteg (kopásálló a fém ékszerek alatt).

---

## 7. Ütemterv (dec. 21 → dec. 24)

| Nap | Nyomtató (~30 óra összesen) | Kézi munka |
|---|---|---|
| **Dec. 21** | hátlap bal fél → (éjjel) hátlap jobb fél | pálcák, csavarok beszerzése; árboc/rúd méretre vágása, pácolása |
| **Dec. 22** | hajótest tat-fél, orr-fél, (éjjel) hullámsáv ×2 | hátlap-felek összeragasztása; hajótest csiszolás + filler |
| **Dec. 23** | vitorla, kos (fej+szarv+nyak), panelek, polcok, apró elemek | festés: hajótest, kos, vitorla-stencil, bemosás, lakk |
| **Dec. 24 délelőtt** | – | összeszerelés, kampók, kötélzet, falra akasztás |

**Összeszerelési sorrend:** hullámsáv → hajótest (csap + epoxi, majd hátulról csavar) → árboc-nyereg + árboc → árbockosár → kereszt-alap + rúdvég-blokkok → rúd → kötél-X sapka → vitorla (pálcákkal) → fülbevaló-panelek + rudak → kos (nyak → fej → szarvak) → zászló → kötélzet → kampók → polcok → kúpok, tálca, láda.

**Ha szűkül az idő**, ebben a sorrendben hagyható el/egyszerűsíthető: kötélzet → térkép-mintázat → hullámsáv (az AMS-hátlapon már ott a tenger) → kincsesláda.

---

## 8. Őszintén: amit nem ellenőriztem

* A modellt nem szeleteltem és nem nyomtattam ki: a nyomtatási idők és tömegek becslések.
* A kosfej geometrikus, egyszerűsített forma (gömbök + csigaszarv), **nem pontos anime-másolat**. A színeket és arányokat érdemes 2–3 anime-képernyőképhez igazítani festéskor; ha organikusabb fej kell, a `M12` STEP-je szobrászprogramban finomítható (a hátsó sík és a ragasztási helyek maradjanak).
* A hátlap 248 mm-es felei a P1S 256 mm-es tálcáján elférnek, de kevés a ráhagyás: a szeletelőben ellenőrizd, hogy nem jelez-e a kizárási zónákra.

---

## 9. CAD

```bash
pip install cadquery shapely trimesh matplotlib
cd merry
python build.py        # STL + STEP + ütközés- és kontúrvizsgálat (~7 perc)
python templates.py    # vitorla-stencil
```
Minden méret: [`params.py`](params.py). A hátlap csavarfuratait a program automatikusan az alkatrészek előfurataiból számolja, így ha bármit áthelyezel, a furatok is követik.

## Egyszínű nyomtatás – kész tálcák (PLA Matte + külön PETG tálca)

A `merry/out/talcak/` mappában 6 előre elrendezett 3MF van (P1S, 256×256). Nyisd meg mindegyiket a Bambu Studióban, válaszd ki a nyomtatót, a filamentet és a lapot, és nyomd meg a Slice gombot:

| Tálca | Fájl | Anyag | Réteg | Megjegyzés |
|---|---|---|---|---|
| 1 | `1_hatlap_bal.3mf` | PLA Matte | 0,2 mm | texturált PEI, előlappal lefelé; **Ironing: top surface** (ez lesz a ragasztós hátoldal) |
| 2 | `2_hatlap_jobb.3mf` | PLA Matte | 0,2 mm | mint fent |
| 3 | `3_hajotest_hullamok.3mf` | PLA Matte | 0,2 mm | 3 fal, 15% gyroid |
| 4 | `4_polcok_lada_kupok.3mf` | PLA Matte | 0,2 mm | polcok: 4 fal |
| 5 | `5_finom_012mm.3mf` | PLA Matte | 0,12 mm | vitorla, fülbevaló-panelek, kos, zászló; fa-támasz (tree support) csak ahol kell |
| 6 | `6_PETG_teherviselok.3mf` | **PETG** | 0,2 mm | csak a 4 kötőelem (M05, M06, M08, M09): 4 fal, 40% kitöltés; sima PEI-n ragasztóstifttel |

### Csempére ragasztás
- A hátlapfelek hátoldalán 5-5 darab 44×44 mm-es sík ragasztópárna van (összesen kb. 190 cm²), egy síkban a bordákkal.
- Szalag: **3M VHB** (4941/5952) vagy **Tesa Powerbond**. A csempét zsírtalanítsd izopropil-alkohollal, a szalag ne kerüljön fuga fölé. Ragasztás után 30 másodpercig nyomd a falhoz, és 24 óráig ne terheld.
- A tartó tömege kb. 1,1 kg, ékszerekkel kb. 1,5 kg.
