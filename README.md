# Mini Task Manager – CI/CD beadandó

Egyszerű magyar nyelvű Flask webalkalmazás SQLite adatbázissal. Feladatok hozzáadása, listázása, állapotváltása és törlése. Oktatási sandbox, hitelesítés nélkül; nem nyilvános éles szolgáltatás.

## Helyi futtatás
Python 3.12 ajánlott. A projekt gyökérkönyvtárában:

```bash
python -m venv .venv
# Windows PowerShell: .venv\Scripts\Activate.ps1
# Linux/macOS: source .venv/bin/activate
python -m pip install -r requirements-dev.txt
python -m pytest -v
python app.py
```
Nyisd meg: http://localhost:8000. Egészségellenőrzés: http://localhost:8000/health.

## Docker
```bash
docker build -t task-manager .
docker run --rm -p 127.0.0.1:8000:8000 task-manager
```
Az adatbázis a konténerben található; a konténer törlésekor elveszik. Helyben a tasks.db fájl tárolja az adatokat.

## GitHub beüzemelése
1. Hozz létre egy üres repositoryt a https://github.com/new oldalon (README nélkül).
2. Csomagold ki a ZIP-et, és nyiss terminált a projekt gyökérkönyvtárában, ahol a .github mappa is található.
3. Az alábbi URL-ben cseréld ki a FELHASZNALO részt a saját GitHub-nevedre, és szükség esetén a repository nevét is.

```bash
git init
git add .
git commit -m "Initial Task Manager and CI/CD pipeline"
git branch -M main
git remote add origin https://github.com/FELHASZNALO/mini-task-manager.git
git push -u origin main
```
Ha a Git név és email hiányát jelzi, állítsd be a git config user.name és git config user.email parancsokkal. A pushhoz GitHub-hitelesítés szükséges.

## Pipeline
A GitHub Actions fülön nyisd meg a CI-CD futást. A build Docker image-et készít és tömörített artifactként menti. A test kilenc Pytest tesztesetet futtat. A main ágon a publish az eredeti image-et commitazonosítóval a GitHub Container Registrybe tölti; a deploy egy külön runneren letölti, elindítja és HTTP-kérésekkel ellenőrzi az egészségi állapotot és a feladat hozzáadását. A nem main ágakon és pull requesteknél nincs publikálás/telepítés. A GHCR a beépített GITHUB_TOKEN-t használja; szervezeti korlátozás esetén engedélyezni kell a csomagírást.

A célkörnyezet egy ideiglenes GitHub Actions runner. Az alkalmazás a deploy job során elérhető a runneren belül, nem tartósan és nem az interneten. Tartós célkörnyezethez külön szerver szükséges. A kurzus követelményei szerint ellenőrizd, hogy az ideiglenes sandbox elfogadott-e.

## Leadási bizonyítékok
- Actions: zöld build, test, publish, deploy jobok képernyőképe.
- Test: Pytest eredmény; Deploy: Smoke test naplója.
- Artifact: a futás oldaláról letölthető docker-image csomag; GHCR: commitazonosítóval jelölt image.
- Helyi alkalmazás: feladat létrehozása, készre állítása, törlése.
- A dokumentációban a tényleges futás URL-je, commitazonosítója és dátuma szerepeljen.

## Ellenőrzési állapot
A projekt teljes CI/CD pipeline-ja 2026. december 12-én
sikeresen lefutott a GitHub Actions sandbox környezetében.

A sikeres CI-CD #3 futtatás eredményei:

- Commit azonosító: 23a3b32
- Teljes pipeline futási idő: 54 másodperc
- Build: sikeres
- Automatikus tesztelés: 9/9 sikeres teszteset
- Tesztelési idő: 0,15 másodperc
- Docker artifact mérete: 43 MB
- GHCR publikálás: sikeres
- Sandbox deploy: sikeres
- Smoke test: sikeres
- Üzleti funkcionalitás ellenőrzése: sikeres

Az alkalmazás helyi Windows környezetben is elindult.

A Definition of Done teljesült. A pipeline automatikusan
előállította, tesztelte, publikálta és telepítette
az alkalmazást, majd ellenőrizte annak működését.

A GitHub Actions sandbox ideiglenes futtatási környezet,
nem biztosít folyamatosan elérhető webszolgáltatást.

A futtatások eredményei:
https://github.com/zsomborgregor-ui/mini-task-manager/actions
