# bawertL Developer Website V0.1.9

Lokale, noch nicht veröffentlichte Weiterentwicklung auf Grundlage von V0.1.5. V0.1.4 bleibt verworfen. HTML, CSS und JavaScript ohne Buildprozess. Keine neuen GitHub-Repositories oder Einstellungen wurden angelegt.

## Lokal öffnen
ZIP vollständig entpacken. `index.html` im Browser öffnen. Für einen zuverlässigen lokalen Test optional im Ordner `python -m http.server 8000` starten und `http://localhost:8000` öffnen. Die GitHub-Abfrage erfordert Internet. Bei Ausfall bleibt der beschriftete Archivstand bzw. ein höchstens 24 Stunden alter lokaler Cache sichtbar. Der Archivstand 10.12.2026 21:40 MEZ stammt aus dem Projektchat (371 Abrufe, 5 Sterne, 5 öffentliche Projekte). Neue Werte werden nur nach vollständiger erfolgreicher Abfrage angezeigt. Alle veröffentlichten Release-Assets werden summiert, keine eindeutigen Nutzer. Die Ansicht zeigt die neueste reguläre Version je Projekt, andernfalls die neueste Vorabversion. API-Limits gelten; 15 Minuten Cache, manuelles Aktualisieren möglich. Keine Zugangsdaten oder API-Tokens im Browser.

## Später veröffentlichen (erst nach Freigabe)
1. Öffentliches Repository `bawertl.github.io` erstellen, sofern der Name frei ist und kein bestehendes Repository verwendet wird.
2. Dateien aus diesem Ordner direkt ins Repository-Root auf `main` hochladen, inklusive `.nojekyll` (falls der Upload versteckte Dateien auslässt, im GitHub-Editor anlegen). Kein zusätzlicher Versionsordner.
3. Settings > Pages > Deploy from a branch > main / (root) > Save. Danach die von GitHub angezeigte Website-Adresse überprüfen.
4. Vor öffentlicher Freigabe Portfolio-Texte und Datenschutz-/Anbieterangaben für den tatsächlichen Betrieb prüfen. Die technische Datenschutzhinweisseite ist kein rechtlich geprüftes Impressum.

## Community
Der bisherige Community-Bereich wurde in V0.1.7 entfernt. Kein Giscus-Widget, keine Umleitung als Ersatz für ein Forum. Ein eigenständiges Ideenforum benötigt eine gesonderte Planung und eine gemeinsame persistente Datenhaltung.

## V0.1.3 – Support und visuelle Tiefe
Korrekte bL.-Marke, Hauptüberschrift ohne Begrüßungszeile. Support-Karte im Startbereich mit Profil, GitHub-Repositoryliste zum freiwilligen Sterngeben und Ko-fi; kein automatisches Sterngeben. Die Projektauswahl bleibt im Portfolio. Statisch geneigte Karte, wärmere Akzente, stärkere Schatten, größere Logo-Bewegung und sichtbarer bewegte Lichteffekte nur im Support-Bereich. Bewegung: Automatisch (System), An (bewusste Überschreibung), Aus. Kein deaktivierter Bewegungsbutton mit Ladekreis. Einstellung lokal gespeichert; alte Pause-Einstellung bleibt aus. Bewegung pausiert bei verborgenem Tab bzw. Studio außerhalb des Bildschirms. GitHub-Statistik und Giscus-Konfiguration unverändert; echte öffentliche Kommentarabgabe bleibt offen. Keine separaten RecompStore-Zahlen. Keine ungeprüften Projektbilder.

## Gestaltung
Responsive, systembasierte Apple-inspirierte Typografie, Hell/Dunkel, DE/EN, Projektfilter. Kompakte Typografie, responsive Navigation, externe Referenzen und interaktive Design-Demonstration. Eigene skalierbare SVG-Marke und neutrale Vektor-Piktogramme statt ungeprüfter Fremdlogos; Projektkarten typografisch, keine erfundenen Screenshots. Externe Einträge sind keine Auszeichnungen. RecompStore und GitHubHelp am 10.12.2026 per Suchindex erneut belegt; Awesome Game Security nach dokumentierter Aufnahme, AI Ranks nur als indirekter Sammlungslink (nicht erneut bestätigt). Porsche-Dashboard nur als Projektvorstellung ohne Download, ohne Fahrzeugdaten. EglantinePS5 neutral beschrieben. Keine ROMs, Binaries oder privaten Projektdateien enthalten.

## Quellen
- https://docs.github.com/en/pages/getting-started-with-github-pages/creating-a-github-pages-site
- https://docs.github.com/en/rest/using-the-rest-api/rate-limits-for-the-rest-api
- https://giscus.app/

## V0.1.5
Kompakte V0.1.3-Proportionen, echte Statistik-Messpunkte (Archivstand 10.12.2026 21:40 MEZ und bis zu 30 erfolgreiche lokale GitHub-Abrufe, keine erfundenen Zwischenwerte), Projekt-Originalbilder über nachgewiesene README-Quellen mit Größenprüfung und Vektorfallback, kompakte Projekt-Detailansichten, Design Lab (Material, Federbewegung, Licht), kleine Ko-fi-Einladung nach dem Portfolio, Timeline und Navigationsreflexe. Externe Logos bleiben neutrale Piktogramme, solange keine geprüften Originale vorliegen. Keine privaten Porsche-Bilder. Giscus benötigt weiterhin echte Einrichtung; keine erfundenen Kommentare. Projektbilder können zusätzliche GitHub-Verbindungen auslösen; technische Datenschutzhinweise wurden ergänzt. Vor Live-Upload testen; bestehende .nojekyll und config.js nicht überschreiben, falls auf GitHub bereits konfiguriert.

## V0.1.6 – Community, Roadmap und öffentliche Daten
- V0.1.5-Layout und Support unverändert. Community-Auswahl pro öffentlichem Projekt (plus Allgemein/Homepage) und vier Themen: Ideen, Fehler, Fragen, Projektwünsche. Giscus lädt erst auf Klick. Je Kombination gibt es einen stabilen, sprachunabhängigen Discussion-Titel (specific + strict); allgemeine Ideen behalten den bisherigen Titel. Die Beiträge sind öffentliche Kommentare/Antworten, keine eigenständige Forum-Software. Neue Discussion-Threads werden auf GitHub erstellt.
- Einmalig auf GitHub: Settings > General > Features > Discussions im Website-Repository aktivieren, Giscus App für dieses Repository installieren, auf https://giscus.app/ das Repository `bawertl/bawertl.github.io` und eine passende Kategorie (z. B. Announcements) wählen; die vier echten Werte in die vorhandene `config.js` eintragen. Test mit GitHub-Anmeldung und realem Beitrag. Die ZIP enthält keine erfundenen IDs.
- Roadmap ist eine kuratierte, zweisprachige Übersicht, keine automatische Zusage neuer Funktionen.
- Neue öffentliche Repositories werden wie bisher beim GitHub-Abruf gefunden. `Update public portfolio data` unter Actions auf `main` einmal per Run workflow starten. Danach geplante Aktualisierung alle sechs Stunden (UTC; Ausführung kann verzögert sein). Workflow benötigt Schreibrecht auf `main` für den GITHUB_TOKEN; falls Branchschutz oder Organisationsregeln dies verhindern, nicht blind deaktivieren, sondern Berechtigungen prüfen. Er schreibt ausschließlich `data/public.json` mit vollständigen echten Statistikabrufen und README-Bildquellen. Keine privaten Repositories, keine Tokens im Browser, keine erfundenen Messpunkte. Bei Statistikfehler kein neuer Messpunkt.
- Die Homepage liest die zentrale JSON-Datei direkt von raw.githubusercontent.com (Fallback auf lokale Datei), da GitHub-Token-Pushes keinen GitHub-Pages-Build auslösen. Keine Umstellung der Pages-Deployment-Einstellungen erforderlich. Die Trendlinie und ihr Delta beziehen sich bei verfügbarer gemeinsamer Historie auf die letzte zentrale Messung; der große Zähler bleibt live bzw. als Cache/Archiv beschriftet. Bis zur ersten zentralen Messung bleibt die lokale Historie ausdrücklich als solche gekennzeichnet. Die Startdatei enthält nur den belegten Archivwert.
- Bilder: Markdown- und HTML-Bilder aus dem öffentlichen README (eigene Repository-Dateien oder GitHub-User-Attachments) werden automatisch als Kandidaten erkannt. Kleine Bilder/Badges und SVGs werden nicht als neue Projektfotos ausgewählt. Die erste geeignete Quelle gewinnt; bei Lade-/Größenfehler wird die nächste Quelle, dann die bisherige feste Quelle und schließlich die Vektorgrafik verwendet. Für ein zuverlässiges Wunschbild ein ausreichend großes PNG/JPG/WebP im README möglichst als erstes geeignetes Bild einbinden. Dateien im Release allein werden nicht automatisch als Screenshot interpretiert. Aktualisierung über den nächsten Workflow-Lauf oder manuell über Actions; Caches können verzögern.
- Upload: alle Update-Dateien in das Repository-Root einschließlich `.github/workflows/sync-public-data.yml`, `scripts/sync_public_data.py` und `data/public.json`. Bestehende `.nojekyll` und `config.js` bleiben unverändert. Bei späteren Versionen die inzwischen gesammelte `data/public.json` nicht durch die Startdatei ersetzen.

## V0.1.7 – Community entfernt
- Community-Bereich, Navigation dorthin, GitHub-Discussions-/Issues-Weiterleitungen und Giscus-Laufzeitlogik entfernt. Datenschutzhinweise angepasst. Roadmap zeigt ein eigenständiges Ideenboard nur als mögliche künftige Funktion. Der frühere Community-Button im Hero führt jetzt zu Updates.
- Layout, Projektbilder, Support, Design Lab, Statistik-Synchronisation und externe Referenzen unverändert. Kein zusätzlicher ungeprüfter Katalogeintrag.
- Update-ZIP enthält nur geänderte Dateien. Die bestehende `.github`-Automation, `data/public.json`, `config.js` und `.nojekyll` nicht überschreiben. Historische Giscus-Beschreibungen oben beziehen sich ausschließlich auf ältere Versionen.

## V0.1.8 – Projekt- und Store-Marken
- Eigenes grün-goldenes Zelda Cheat Menu Logo mit bL.-Signatur als lokales WebP auf der Projektkarte. Die Detailansicht behält die dynamischen README-Screenshots und das Logo als letzten Fallback.
- RecompStore: offizielle helle/dunkle SVG-Wortmarken aus dem Anbieter-README (https://github.com/elripalda/RecompStore), direkt vom Anbieter geladen.
- AI Rank: Ladeversuch über den üblichen Favicon-Endpunkt `https://airanks.app/favicon.ico`; dieser ist nicht bestätigt. Bei Ladefehler bleibt das vorhandene Symbol sichtbar. Externe Originaldateien konnten nicht abgerufen werden; kein nachgezeichnetes Fremdlogo.
- Keine bestätigte ProsperoStore-Listung hinzugefügt.
- Bestehende GitHub Actions, gemeinsame Statistiken, Daten, Konfiguration und übrige Projektbilder unverändert.

## V0.1.9 – Kompakter Abschluss
- Roadmap und Über-mich-Bereich vollständig aus der Homepage entfernt, einschließlich Navigation und zugehöriger deutscher/englischer Texte. Neueste Updates bleiben erhalten.
- Alle übrigen Inhalte und Funktionen unverändert; Workflow, Statistikdaten, Konfiguration und Logos nicht im Update enthalten.
