# Promenix

En promenadkarta över södra Skåne för iPhone. Appen spelar in promenader med låst skärm och färgar vägarna efter hur ofta du gått dem.

## 1. Bygg appen på GitHub

En iPhone-app kan bara byggas på en Mac. GitHub lånar ut en.

1. Skapa ett konto på github.com och ett nytt repository, till exempel `promenix`. Gör det till Public om bygget ska vara gratis. Här finns inga promenader, bara appens kod.
2. Välj "uploading an existing file" och dra in allt i den här mappen, även mappen `.github`. Dra in innehållet, inte själva mappen. Tryck på Commit changes.
3. Öppna fliken Actions. Bygget "Bygg Promenix" startar av sig självt. Om det inte gör det: välj det i listan och tryck på Run workflow.
4. När bocken är grön: öppna bygget, ladda ner `Promenix-iPhone` och packa upp filen `Promenix.ipa`.

Blir det ett rött kryss: ladda ner `bygglogg` på samma sida och skicka den till Claude.

## 2. Installera från Windows

1. Installera iTunes från apple.com (inte från Microsoft Store) och Sideloadly från sideloadly.io.
2. Koppla in telefonen med kabel, lås upp den och välj Lita på.
3. Öppna Sideloadly, dra in `Promenix.ipa`, skriv ditt Apple-id och tryck på Start. Ditt Apple-id går via ett program från en tredje part. Använd gärna ett separat Apple-id om det känns bättre.
4. På telefonen: Inställningar, Allmänt, VPN och enhetshantering, tryck på ditt Apple-id och välj Lita på.
5. Slå på Inställningar, Integritet och säkerhet, Utvecklarläge. Telefonen startar om.

Med ett gratis Apple-id slutar appen öppna efter 7 dagar och måste förnyas. Slå på automatisk förnyelse i Sideloadly, så sköter datorn det när den är igång och når telefonen. Ta inte bort appen, då försvinner promenaderna. Med ett betalt utvecklarkonto håller installationen ett år.

## Innehåll

- `www/` är själva appen
- `prepare_ios.py` lägger till platsbehörighet, bakgrundsläge och ikon
- `.github/workflows/bygg.yml` är byggreceptet

Kartdata © OpenStreetMap-bidragsgivare, © OpenMapTiles, via OpenFreeMap. Kustlinje: geoBoundaries (CC BY). Höjder: AWS Terrain Tiles (EU-DEM, Copernicus). Tätorter: Natural Earth. Typsnitt: Familjen Grotesk (OFL).
