# bawertL Developer Website V0.1.5

Lokale, noch nicht veröffentlichte Weiterentwicklung auf Grundlage von V0.1.3 (V0.1.4 wird ersetzt). HTML, CSS und JavaScript ohne Buildprozess. Keine neuen GitHub-Repositories oder Einstellungen wurden angelegt.

## Lokal öffnen
ZIP vollständig entpacken. `index.html` im Browser öffnen. Für einen zuverlässigen lokalen Test optional im Ordner `python -m http.server 8000` starten und `http://localhost:8000` öffnen. Die GitHub-Abfrage erfordert Internet. Bei Ausfall bleibt der beschriftete Archivstand bzw. ein höchstens 24 Stunden alter lokaler Cache sichtbar. Der Archivstand 10.12.2026 21:40 MEZ stammt aus dem Projektchat (371 Abrufe, 5 Sterne, 5 öffentliche Projekte). Neue Werte werden nur nach vollständiger erfolgreicher Abfrage angezeigt. Alle veröffentlichten Release-Assets werden summiert, keine eindeutigen Nutzer. Die Ansicht zeigt die neueste reguläre Version je Projekt, andernfalls die neueste Vorabversion. API-Limits gelten; 15 Minuten Cache, manuelles Aktualisieren möglich. Keine Zugangsdaten oder API-Tokens im Browser.

## Später veröffentlichen (erst nach Freigabe)
1. Öffentliches Repository `bawertl.github.io` erstellen, sofern der Name frei ist und kein bestehendes Repository verwendet wird.
2. Dateien aus diesem Ordner direkt ins Repository-Root auf `main` hochladen, inklusive `.nojekyll` (falls der Upload versteckte Dateien auslässt, im GitHub-Editor anlegen). Kein zusätzlicher Versionsordner.
3. Settings > Pages > Deploy from a branch > main / (root) > Save. Danach die von GitHub angezeigte Website-Adresse überprüfen.
4. Vor öffentlicher Freigabe Portfolio-Texte und Datenschutz-/Anbieterangaben für den tatsächlichen Betrieb prüfen. Die technische Datenschutzhinweisseite ist kein rechtlich geprüftes Impressum.

## Community
Derzeit funktionieren die Links zu Zelda Discussions und zu Issues je öffentlichem Projekt, sofern diese auf GitHub aktiviert sind. Kein vorgetäuschter Chat und keine lokale Schein-Kommentarfunktion. Für echte eingebettete Kommentare: Discussions im Website-Repository aktivieren, Giscus App für dieses Repository installieren, https://giscus.app/ konfigurieren und die vier Werte repo, repoId, category, categoryId in `config.js` eintragen. Das Widget wird erst per Klick geladen. Mapping ist `specific`, Term `bawertL Website Community`; Beiträge sind öffentlich, GitHub-Login nötig. Vor Veröffentlichung konfigurierte Kommentarerstellung testen. Keine anonyme Chatbox oder Echtzeit-Chatfunktion in V0.1.3.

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
