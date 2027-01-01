# Kingdom Come: Deliverance II en català

Mod de text que posa **Kingdom Come: Deliverance II** en català: subtítols dels diàlegs, menús, inventari, missions, diari, còdex, avantatges, llibres, cartes i tutorials.

El català ocupa el lloc del text en castellà. No es toca cap fitxer original del joc: el mod és una carpeta a part que es pot esborrar quan vulguis.

> **Avís important.** La traducció s'ha fet automàticament amb la IA **Claude** d'Anthropic (mira [Com s'ha fet](#com-sha-fet)) a partir del text castellà, entre el desembre de 2026 i el gener de 2027, i **ningú l'ha revisada sencera**. Hi trobaràs errors: gèneres equivocats, respostes que no acaben de lligar amb la frase anterior, rimes i jocs de paraules adaptats lliurement.
>
> **Les correccions són benvingudes: obre una [*issue*](https://github.com/alviur/kingdomcomedeliverance2-catala/issues)** amb el text que has vist al joc i com hauria de dir (mira [Com proposar una correcció](#com-proposar-una-correcció)).

## Requisits

- **Kingdom Come: Deliverance II** per a PC. El mod s'ha fet amb el text de la **versió 1.5**.
- Has de tenir el joc. Aquest repositori no en conté cap fitxer original.

Només s'ha provat amb la versió de GOG, i de manera molt limitada: una prova pilot amb el menú principal i l'inici del joc. La resta del text només ha passat comprovacions automàtiques.

## Instal·lació

1. Baixa aquest repositori: botó verd **Code** → **Download ZIP**, i descomprimeix-lo.
2. Obre la carpeta del joc. A Steam: clic dret sobre el joc → *Gestiona* → *Explora els fitxers locals*. A GOG Galaxy, l'opció per mostrar la carpeta és al menú de gestió de la instal·lació.
3. Dins la carpeta del joc, crea una carpeta que es digui `Mods` si no existeix.
4. Copia-hi la carpeta `kcd_catala` que trobaràs dins de `mod` en aquest repositori. Ha de quedar així:

   ```
   <carpeta del joc>\
     Mods\
       kcd_catala\
         mod.manifest
         Localization\
           Spanish_xml.pak
   ```

5. Si dins de `Mods` hi ha un fitxer `mod_order.txt` (el creen gestors de mods com el Vortex), obre'l i afegeix-hi una línia amb `kcd_catala`. Si no hi és, en principi no cal que el creïs; si el joc continua en castellà, crea'l amb aquesta única línia.
6. Engega el joc i, a les opcions d'idioma, posa l'**idioma del text en castellà (Español)**. El text que veuràs serà el català.

L'idioma de les veus no canvia: tria el que vulguis.

No canviïs el nom de la carpeta ni el del fitxer `Spanish_xml.pak`: el joc els necessita així.

### Com saber si funciona

Al menú principal hi ha de dir **Nova partida** i **Configuració**.

### Si continua en castellà

- Comprova que l'idioma del text és *Español*.
- Comprova que no hi ha una carpeta de més, com ara `Mods\kcd_catala\kcd_catala`.
- Si fas servir el Vortex, mira si `Mods\mod_order.txt` encara té la línia `kcd_catala`: el Vortex reescriu aquest fitxer.
- Tanca el joc del tot i torna'l a obrir.
- El fitxer `kcd.log`, a la carpeta del joc, diu quins mods ha carregat. Busca-hi `kcd_catala`.

## Desinstal·lació

Esborra la carpeta `Mods\kcd_catala` i, si l'hi havies afegida, la línia `kcd_catala` de `mod_order.txt`. El joc torna a mostrar el castellà original.

## Què hi ha traduït i què no

**En català** (193.431 de les 204.083 cadenes de text del joc):

- Subtítols dels diàlegs, de les escenes i de les frases que diuen els personatges de passada.
- Menús, HUD, mapa, inventari i objectes.
- Missions, objectius, diari, còdex, llibres i cartes.
- Habilitats, avantatges, efectes, minijocs i tutorials.

**Sense canvis** (10.652 cadenes): noms propis, crèdits, cadenes buides, textos idèntics en les dues llengües i les frases que els personatges diuen en hongarès, alemany, llatí, francès o romaní.

**No comprovat:**

- El text que pugui estar dibuixat dins dels vídeos, d'imatges o de textures.

**Altres limitacions:**

- Si una actualització del joc canvia o afegeix text, aquelles línies poden sortir en castellà o amb la traducció antiga fins que s'actualitzi el mod.
- Alguns textos poden no cabre bé en botons o panells.

## Contingut del repositori

| Carpeta | Què hi ha |
|---|---|
| `mod/kcd_catala/` | El mod llest per copiar a la carpeta `Mods` del joc. |
| `text/` | Tot el text català, un fitxer per cada taula del joc i una cadena per línia. És la font del fitxer del mod. |
| `tools/build_mod.py` | Genera `Spanish_xml.pak` a partir de `text/`. |
| `tools/extract_original.py` | Extreu el text castellà del teu joc per comparar-lo. |
| `tools/apply_review.py` | Aplica una correcció o una confirmació i regenera el mod i les dades de la pàgina. |
| `tools/build_site.py` | Genera les dades de la pàgina de revisió a partir de `text/`. |
| `tools/catala.py` | Funcions compartides per les altres eines. |
| `docs/` | La pàgina de revisió (GitHub Pages), el glossari castellà → català (`GLOSSARY.md`, amb les notes en anglès) i la llista de noms i termes triats (`NAMES.md`). |

## Pàgina de revisió col·lectiva

**[alviur.github.io/kingdomcomedeliverance2-catala](https://alviur.github.io/kingdomcomedeliverance2-catala/)**

Aquest projecte parteix d'una idea senzilla: una traducció automàtica és un esborrany, i qui hi juga la pot anar millorant. A la pàgina pots:

- **cercar** qualsevol frase tal com surt al joc i proposar-ne la correcció amb un formulari;
- **revisar deu frases a l'atzar** i dir quines són correctes i quines no;
- veure **quantes frases ha revisat una persona** fins ara. La resta són traducció automàtica sense revisar.

Les propostes s'envien com a *issues* d'aquest repositori (cal un compte de GitHub, que és gratuït).

## Com proposar una correcció

Si trobes un error, **obre una [*issue*](https://github.com/alviur/kingdomcomedeliverance2-catala/issues)** en aquest repositori. No cal saber programar. Ajuda molt que hi posis:

- el text tal com surt al joc (en català), copiat o en una captura de pantalla;
- com creus que hauria de dir;
- on l'has vist (missió, personatge, menú...), si ho recordes.

Si l'error es repeteix a tot el joc (per exemple, un nom mal traduït), digues-ho: es pot corregir de cop a totes les línies.

## Com corregir una traducció tu mateix

Necessites Python 3.8 o posterior (no cal cap paquet addicional).

1. Obre el fitxer de `text/` que correspongui amb un editor de text que desi en **UTF-8** (per exemple VS Code o Notepad++). Els diàlegs són a `text_ui_dialog.csv`, les missions a `text_ui_quest.csv`, els objectes a `text_ui_items.csv` i els menús a `text_ui_menus.csv`. **No els facis servir amb l'Excel**, que n'espatlla el format.
2. Cada línia té aquest format:

   ```
   clau|text
   ```

   Canvia només el text, que és tot el que hi ha després de la primera barra `|`.
3. Respecta sempre:
   - les etiquetes: `<br/>`, `<paragraph>...</paragraph>`, `<accent>...</accent>`, `<strong>...</strong>`;
   - les variables: `$nom;`, `{0}`, `%s`, i les claus i barres `{...|...}`;
   - els dos caràcters `\n`, que representen un salt de línia;
   - que cada cadena ocupi una sola línia del fitxer.
4. Torna a generar el fitxer del mod, des de la carpeta del repositori:

   ```
   python tools/build_mod.py
   ```

5. Copia la carpeta `mod/kcd_catala` a `Mods` dins la carpeta del joc i reinicia'l.

Si vols compartir la correcció, obre una [*issue*](https://github.com/alviur/kingdomcomedeliverance2-catala/issues) explicant el canvi, o una *pull request* amb el canvi a `text/`.

### Per a qui manté el repositori: aplicar les propostes rebudes

Una correcció acceptada:

```
python tools/apply_review.py fix ui_NewGame "El text corregit"
```

La mateixa correcció a totes les línies que tinguin exactament el mateix text:

```
python tools/apply_review.py fix-all ui_NewGame "El text corregit"
```

Frases que algú ha confirmat com a correctes:

```
python tools/apply_review.py ok ui_NewGame ui_Credits
```

L'eina comprova que les etiquetes i variables es conserven, actualitza `text/`, torna a generar `Spanish_xml.pak` i les dades de la pàgina, i apunta la frase com a revisada. Després només cal fer *commit* i *push*.

### Veure el text original del teu joc

Per comparar amb el castellà, pots extreure el text del teu joc (no s'inclou aquí):

```
python tools/extract_original.py "<carpeta del joc>"
```

Crea una carpeta `original/` amb les mateixes claus que `text/`. Git la ignora: no la publiquis.

## Com s'ha fet

1. S'ha extret el text castellà de `Localization\Spanish_xml.pak`, que és un fitxer zip amb taules XML.
2. S'ha traduït del castellà al català amb Claude, per 210 lots i amb un glossari comú, fent servir el text anglès només com a ajuda per al sentit. Gairebé tot ho ha traduït el model **Claude Fable 5.2** (`claude-fable-5-2`); el final de nou lots de diàleg, unes 3.300 frases, i la passada final de coherència són de **Claude Opus 5.6** (`claude-opus-5-6`).
3. Cada lot ha passat una comprovació automàtica: cap línia perduda, etiquetes i variables intactes, avisos per textos massa curts o amb restes de castellà.
4. Una passada final ha unificat els noms que els lots havien traduït de maneres diferents.
5. S'ha empaquetat com a taules de correcció (`<taula>__kcd_catala.xml`), que el joc aplica fila per fila damunt del text castellà.

La comprovació és automàtica i només detecta errors de forma. La qualitat de la traducció no s'ha verificat línia per línia.

## Avís legal

Projecte fet per aficionats, sense ànim de lucre i sense cap relació amb Warhorse Studios ni Deep Silver. *Kingdom Come: Deliverance* i el text original del joc són propietat dels seus titulars; aquest repositori només en conté la traducció al català i no inclou cap fitxer original del joc.
