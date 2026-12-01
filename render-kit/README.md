# VONKIO render kit – krajské posty a Objav Slovensko (JPEG pre Instagram)

Vyrába hotové slidy krajského postu (schválená šablóna 1. 11. 2026, 1080×1350) a postu Objav Slovensko. Stories sa nerenderujú.

## Jediný spôsob od 2. 12. 2026: spec → GitHub (Composio) → GitHub Actions render → stĺpec W
- 30. 11. 2026 nevyšiel ani jeden post: plánovaná úloha nesmie robiť `git push` (proxy 403 „repozitár nie je povolený pre plánovanú úlohu“), grafika ostala len v behu a posty v stave Návrh.
- Preto renderuje **GitHub Actions** workflow „Render postov“ (`.github/workflows/render.yml` v repozitári **jakubpazurik/vonkio-posts**). Spustí sa automaticky pri každej zmene `specs/*.json`, vyrenderuje JPEG do `posts/<week>/<SK>/` a commitne ich (VONKIO bot). Trvá ~1–2 min, je zadarmo (verejný repozitár).
- Pondelkový beh nahráva IBA textové specy cez Composio `GITHUB_CREATE_OR_UPDATE_FILE_CONTENTS` (Composio GitHub účet jakubpazurik). Žiadny git push, žiadne nahrávanie obrázkov cez chat.
- Otestované 1. 12. 2026: commit specu cez Composio → Actions run „success“ → nové JPEG v repozitári identické s lokálnym renderom.
- Ručné spustenie: GitHub → Actions → Render postov → Run workflow (voliteľne cesta k specu).

## Kde sú súbory (repozitár jakubpazurik/vonkio-posts)
- `render-kit/render_wb.py` – krajské posty → `OUT/<week>/<SK>/NN-SK-NN-*.jpg`
- `render-kit/render_mm.py` – Objav Slovensko → `OUT/<week>/MM/NN-MM-*.jpg`
- `render-kit/render_specs.py` – vyrenderuje zadané specy do `posts/` v aktuálnom priečinku (používa ho workflow aj lokálna kontrola)
- `render-kit/assets.json` – písma (Anton, Josefin Sans, Manrope) a logá
- `specs/<week>.json`, `specs/<week>-MM.json` – spec každého týždňa (vzor: `specs/2026-W49.json`, `specs/2026-W49-MM.json`)
- `posts/<week>/<SK>/…jpg` – hotová grafika; verejné odkazy `https://raw.githubusercontent.com/jakubpazurik/vonkio-posts/main/posts/<week>/<SK>/<súbor>.jpg`
- Kópie rendererov v projekte (`claude/render-kit/render*.py`) sú staré – platí verzia v GitHube.

## Postup v pondelkovom behu (Časť C)
1. Spec z CONTENT_QUEUE (texty presne) → `/home/claude/specs/<week>.json` a `<week>-MM.json`.
2. (Voliteľne) `git clone --depth 1` (iba čítanie) a lokálny render `python3 vonkio-posts/render-kit/render_specs.py <specy>` na kontrolu slidov (Read) a náhľad.
3. Composio `GITHUB_CREATE_OR_UPDATE_FILE_CONTENTS` → `specs/<week>.json`, potom `specs/<week>-MM.json` (branch main).
4. Čakať na Actions run „Render postov“ (api.github.com/repos/jakubpazurik/vonkio-posts/actions/runs) – status completed, conclusion success.
5. Zoznam JPEG cez api.github.com …/git/trees/main?recursive=1, HEAD kontrola raw odkazov (200, image/jpeg).
6. CONTENT_QUEUE: W = odkazy (jeden na riadok, poradie slidov), potom O = „Naplánované“. Pri chybe „Návrh“ + dôvod vo V + okamžitá push notifikácia.

Zverejňovanie robia úlohy „VONKIO autopost“ (claude/VONKIO_autopost.md). Ak je W prázdny, autopost si odkazy nájde v `posts/<week>/<SK>/` sám; ak dnešný post nie je „Naplánované“, pošle majiteľovi upozornenie (žiadne tiché zlyhanie).

## Formát spec.json (krajské posty)
```json
{
 "week": "2026-W48",
 "dates": "23.–29. 11.",
 "posts": [
  {
   "kraj": "Bratislavský", "sk": "BA",
   "hook": [["7 TIPOV",0],["NA TENTO TÝŽDEŇ",0],["V BRATISLAVE",1]],
   "count": 7,
   "tyzden": [{"day":"ŠT 26.11","name":"Nervy","sub":"Majestic Music Club · 20:00","score":65}],
   "mimo": [{"day":"PI 27.11","name":"Názov","sub":"Mesto · Venue · 20:00","score":66}],
   "cards": [
     {"genre":"Punk rock","when":"Piatok · 18:00","date":"27.11","title":"Horkýže Slíže",
      "lineup":"**Horkýže Slíže**, hosť **Smola a Hrušky**","venue":"**PEUGEOT aréna**, Bratislava","tickets":"Vstupenky: TicketLIVE","score":81},
     {"...": "karta #2"}
   ],
   "follow": ["NEZMEŠKAJ","ĎALŠIU."]
  }
 ]
}
```
- `kraj` presne: Bratislavský, Trnavský, Trenčiansky, Nitriansky, Žilinský, Banskobystrický, Prešovský, Košický. Skratky (priečinky): BA, KE, ZA, BB, NR, PO, TT, TN, MM.
- `hook`: riadky veľkými písmenami; `1` = zvýraznený riadok (prechod farieb kraja, väčší) – zvyčajne mesto. 3–5 riadkov.
- `count`: číslo v nálepke = počet akcií na slidoch Tento týždeň + Mimo mesta.
- `tyzden`: 5–7 riadkov (menej je OK), zoradené podľa dátumu. Neznámy čas = „noc“.
- `mimo`: prázdne pole = slide Mimo mesta sa vynechá (číslovanie strán sa prispôsobí).
- `cards`: presne 2 (najvyššie VONKIO skóre v kraji). `lineup`, `venue`, `tickets` sú voliteľné – chýbajúce vynechaj, nič nevymýšľaj. `**text**` = tučné.
- `follow`: 2 riadky; druhý je zvýraznený.

## Formát spec Objav Slovensko
Pozri `specs/2026-W49-MM.json`: week, dates, hook, cats[{slug, tag, title (HTML s `<span class="gt">`), rows[{day, date, name, obec, sub, kraj}]}], follow, follow_note.
