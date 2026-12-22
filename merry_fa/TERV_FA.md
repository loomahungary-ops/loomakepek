# Going Merry ékszertartó – falapos változat (40×30 cm)

![ferdén](renders/angle.png)

**Felépítés:** 400×300 mm-es festett rétegelt lemez, rajta 3D nyomtatott elemek. Fából csak a falap készül.
- **Festett részek:** PLA Matte fehér (fehér alapon élénkek maradnak a színek).
- **Kampók és illesztőhüvelyek:** fekete PETG Matte, festés nélkül.

**3D látványterv:** `latvanyterv_3d.html` (böngészőben forgatható).

**Összeszerelés:** az alkatrészek apró **illesztőhüvelyekre** ülnek, így mindegyik csak egyféleképpen kerülhet a helyére. Hátulról mindössze **19 csavar** kell.

## Elrendezés (mm, a falap bal alsó sarkától)

| Elem | Hely |
|---|---|
| Falap | 400 × 300 × 6, R15 lekerekített sarkok, horizont y = 122 |
| Going Merry | x 81–319, y 104–258 (a `merry/` modell 0,73-as méretben, 2 mandarinfával) |
| Kampók | x 18 / 41 / 64 és 336 / 359 / 382, a lapból 30 mm-re állnak ki |
| Fülbevaló-vitorla | x 8–74, y 128–228 (18 pár) |
| Térkép-tekercs | x 326–392, y 128–222 (18 pár) |
| Polc | x 15–385, teteje y 44, 60 mm mély, 2 félből, 4 konzollal |
| A polcon | láda · 3 gyűrűkúp · tálca |

## Nyomtatás: 3 tálca

**Egy fájlban az összes tálca:** `out/Going_Merry_osszes_talca.3mf`. Megnyitás után:
1. Válaszd ki a P1S-t.
2. Az **1. filament PLA Matte fehér**, a **2. filament PETG Matte fekete**.
3. Nyomd meg a „Slice all” gombot.

A különálló tálcák az `out/talcak/` mappában vannak:

| Tálca | Fájl | Anyag |
|---|---|---|
| 1 | `1_hajotest_panelek_finom_PLA.3mf`: hajótest, panelek, vitorla, kos, zászló, árbockosár, fák | PLA Matte fehér, texturált PEI |
| 2 | `2_polc_targyak_PLA.3mf`: polc, láda, kúpok, tálca, rudak | PLA Matte fehér; polc 4 fal |
| 3 | `3_kampok_huvelyek_PETG.3mf`: 6 kampó + 40 hüvely | PETG Matte fekete |

Az 1. tálcán az apró részek (kosfej, szarvak, vitorla, zászló, árbockosár, fák) objektumszintű 0,12 mm-es rétegmagasságot kaptak, a többi 0,2 mm. Ha a Bambu Studio szól, hogy egy tálcán nem lehet kétféle rétegmagasság, állítsd az egész tálcát 0,16 mm-re.

## Bevásárlólista

- 6 mm-es nyír rétegelt lemez, 400×300 mm (barkácsáruházban méretre vágják).
- **19 db 3,0×12 mm-es süllyesztett fejű, A2 rozsdamentes facsavar** (vegyél 20-at).
- Fúrószárak: Ø3,5, Ø4, Ø6, és egy süllyesztőfúró. Szigetelőszalag a mélységjelöléshez.
- 2 komponensű epoxi (5 perces).
- 5 db Ø3 mm-es csap. Lehet Ø3-as fapálca, vagy 1,75-ös filament dupla szála.
- Festéshez:
  - fehér gesso vagy akril alapozó;
  - akril festékek (például Pentart);
  - **Posca** akril filc (PC-1M, PC-3M);
  - vizes bázisú **poliuretán matt lakk**.
- 3M VHB vagy Tesa Powerbond szalag, 1 m.
- 1 mm-es pamut- vagy jutazsinór (a kötélzethez, nem kötelező).
- Szilikon csúszásgátló pöttyök.

---

## Összeszerelés lépésről lépésre

Képes, 11 lépéses változat: [Osszeallitasi_utmutato.pdf](Osszeallitasi_utmutato.pdf) (a képek a `renders/osszeallitas/` mappában vannak; újragenerálás: `python3 osszeallitas_src.py`).

### A) A falap előkészítése (1. nap)
1. **Sablon:** nyomtasd ki a `sablon_falap_1to1.pdf` 6 lapját **tényleges méretben (100%)**. Mérd le a 100 mm-es vonalzót, aztán ragaszd össze a lapokat az átfedéseknél.
2. **Rögzítés:** tedd a sablont a falapra, a fekete kontúr a lap széléhez essen, és ragaszd le festőszalaggal.
3. **Piros ⊕ pontok (19 db):** fúrj **Ø3,5 mm-es átmenő** lyukat, majd elölről **Ø6 mm-rel 3 mm mélyen** (szalagzászló a fúrón 3 mm-nél).
4. **Kék ○ pontok (17 db):** csak **Ø6 mm, 3 mm mélyen**. Ezek **nem mennek át** a lapon.
5. **Lila ○ pontok (2 db):** **Ø4 mm, 3 mm mélyen**. Ide kerülnek a vitorlatartó pálcák.
6. **Süllyesztés:** fordítsd meg a lapot, és süllyeszd a 19 átmenő furatot, hogy a csavarfej a hátoldallal egy síkban legyen.
7. **Mielőtt leveszed a sablont:** grafitpapírral vagy ceruzával vidd át a lapra a horizont vonalát és a hajó körvonalát.

### B) Festés (1–2. nap)
8. **Csiszolás:** csiszold át a lapot P180-assal, majd P240-essel.
9. **Alapozás:** 2 réteg gesso vagy fehér akril alapozó, a rétegek között P320-as csiszolás.
10. **Ég:** felülről lefelé világosodó kék színátmenet, fehér felhőkkel.
11. **Tenger:** a horizont alatt sötétkék, ecsetvonásokkal, a habok a végén tiszta fehérrel.
12. **Kontúrok:** a kontúrokat és apró részleteket **Posca** filccel húzd. Alkoholos filcet (Sharpie, Edding) ne használj, mert a lakk alatt szétfut.
13. **Lakk:** **24 óra** száradás után jöhet az első, **vékony** lakkréteg (spray, vagy egy irányban húzott puha ecset), majd még 1–2 réteg PU matt lakk. Fürdőszoba miatt a hátoldalt és az éleket is lakkozd. A furatokba ne folyjon lakk; ha mégis, fúrd ki újra.

### C) A nyomtatott részek festése (a falap száradása közben)
14. **Hajó:** a hajótest barna, a korlát és a díszléc fehér. A kosfej fehér, a szarvak sárgák. A mandarinfák zöldek, a termések narancssárgák.
15. **Vitorla:** a `sablon_vitorla_stencil.pdf` alapján rajzolod rá Posca filccel a szalmakalapos koponyát.
16. **Térkép:** iránytű és piros szaggatott útvonal.
17. **Lakk:** minden festett részre jön, a kampókra és a hüvelyekre nem.

### D) Modulok összerakása az asztalon (az epoxi 5 perc alatt köt)
18. **Hajótest:** a két felet 2 csappal és epoxival ragaszd össze. Ragaszd a 2 mandarinfát a tatfedélzetre.
19. **Árboc-egység:**
   - dugd az árbocot a hajótest furatába;
   - húzd rá az árbocnyerget (M05) és az árboc-keresztet (M06);
   - told át a vitorlarudat a kereszten, és ragaszd rá a kötél-X sapkát;
   - ragaszd az árboc tetejére az árbockosarat, a zászlórudat és a zászlót.

   **Mielőtt az epoxi megköt,** tedd a hajó-modult a falapra a hüvelyekre (lásd 22. lépés), hogy a nyereg és a kereszt a helyére üljön.
20. **Kos:** a nyakra ragaszd a fejet, a fejre a két szarvat.
21. **Polc, panelek:**
   - a két polcfelet 3 csappal és epoxival illeszd össze;
   - a vitorla-panelre ragaszd a rudat, a térképre a két tekercset.

### E) Felszerelés a falapra (kb. 30 perc)
22. **Hüvelyek:** nyomd bele mind a 36 hüvelyt a falap Ø6-os fészkeibe. 2 mm-t kilógnak. Ha lazák, egy csepp pillanatragasztó elég.
23. **Pálcák:** dugd be a 2 vitorlatartó pálcát a lila furatokba, egy csepp epoxival.
24. **Felhelyezés:** tedd fel a modulokat a sablon címkéi szerint: **H01–H06** kampók, **M15/M16** panelek, **M01/M02** hajó (az árbocnyereg és a kereszt a modullal együtt jön, nincs külön rögzítési pontjuk), **M11** kos, **M22/M23** polc. Mindegyik csak egyféleképpen ül rá a hüvelyekre.
25. **Csavarozás:** fektesd a lapot óvatosan az elejére egy puha törölközőre, és hátulról hajtsd be a **19 csavart**, mindegyiket a piros furatokba.
26. **Vitorla:** fordítsd vissza a lapot, és ragaszd a vitorlát a két pálcára és a vitorlarúdra.
27. **Kötélzet (nem kötelező):** 2 zsinór az orrtól és a tattól az árbockosárig.
28. **Polcra kerülnek:** gyűrűkúpok szilikon pöttyökkel, tálca, kincsesláda.

### F) Felragasztás a csempére
29. **Csempe:** zsírtalanítsd izopropil-alkohollal.
30. **Szalag:** a hátoldalra kerüljön **8 db 10 cm-es VHB csík**, egyenletesen elosztva. A csíkok ne kerüljenek fuga és csavarfej fölé.
31. **Nyomás:** nyomd a lapot 30 másodpercig erősen a falhoz, és **24 óráig ne akassz rá semmit**.

---

## Őszintén
- A hosszú nyakláncok a fülbevaló-panelek előtt lógnak, és eltakarják egy részüket. A rövidebb láncok mutatnak itt a legjobban.
- A polcon csak ékszer legyen, nehéz tárgy (például parfüm) ne.
- Fürdőszobában a zuhanytól legalább 1–1,5 m-re legyen, ne radiátor fölött.
- **Ellenőrizve:** a CAD-ben nincs nem szándékos ütközés, és egyik alkatrész sem lóg ki a lapról.
- **Falvastagság:** minden STL-en lemértem. A fő felületek mindenhol legalább 1 mm vastagok. Az árbockosárban, az árboc-keresztben és a hajótestben van néhány tized milliméteres élszilánk (a felület kevesebb mint 1%-a), ezeket a szeletelő egyszerűen kihagyja, látható hibát nem okoznak.
- **Nincs még kipróbálva:** szeletelés és próbanyomtatás. A hüvelyek illeszkedését (Ø5,9 a Ø6-os fészekben) érdemes először 1–2 darabbal kipróbálni.

## CAD
```
python build_fa.py      # STL + STEP + parts.csv + screws.json
python plates_fa.py     # 4 tálca (3MF)
python bambu_project.py # egyetlen több tálcás Bambu projekt
python templates_fa.py  # falap-sablon + vitorla-stencil
python export_viewer_fa.py <mappa>
```
