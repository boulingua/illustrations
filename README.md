# Boulingua · Zeichnungen für den Sprachunterricht

**254 Kursmotive und neun zusätzliche Vorlagenmotive** für den Unterricht in Deutsch, Englisch und Französisch. Für die 254 Kursmotive liegen Bildtitel in allen drei Sprachen vor. Derselbe Gegenstand kann in mehreren Kursen als Gesprächsanlass dienen.

| [Begrüßung](plates/001.svg) | [Ankunft in Basel](plates/135.svg) | [Windräder](plates/215.svg) |
|:---:|:---:|:---:|
| ![Zwei Menschen winken einander zu](plates/001.svg) | ![Ein Reisender am Fluss](plates/135.svg) | ![Windräder auf einem Hügel](plates/215.svg) |

## Finden und verwenden

- [Alle Motive ansehen](GALERIE.md) oder [die Sammlung herunterladen](https://github.com/boulingua/illustrations/archive/refs/tags/v1.2.0.zip). Die SVG-Dateien lassen sich im Browser öffnen und ohne Qualitätsverlust vergrößern.
- [Boulingua Lab](https://github.com/boulingua/boulinguaLab) zeigt die Zeichnungen in den digitalen Lernblättern. Bearbeite die Aufgaben mit den Kursen für [Deutsch](https://boulingua.github.io/daf/), [Englisch](https://boulingua.github.io/efl/) und [Französisch](https://boulingua.github.io/fle/).
- [Bildverzeichnis](plates.json) mit Nummern, Titeln, Dateipfaden und SHA-256-Prüfsummen. [Lernblattverzeichnis](worksheets.json) mit der passenden Bildnummer, dem Alternativtext, dem öffentlichen Quellstand und dem Link zum PDF. Die Prüfsumme dort gehört zum PDF des angegebenen Stands.

## Neun Motive für Vorlagen

Die zweite Serie gehört zu den Unterrichtsmustern für drei A1-Situationen. Die neun Motive wurden direkt als Vektorpfade ohne Bildvorlagen gezeichnet. Die [Dateiliste](templates.json) enthält Bildbeschreibungen, Prüfsummen und Lizenzangaben. Diese Zeichnungen haben eigene Namen und ändern die Zuordnung der 720 Lernblätter nicht.

| | The new club · EFL | Unser neuer Kurs · DaF | Le club de dessin · FLE |
|---|---|---|---|
| Lernblatt | ![Ein Buch zum Anhören](templates/efl-learner.svg) | ![Noch ein Platz am Tisch](templates/daf-learner.svg) | ![Eine Birne als Modell](templates/fle-learner.svg) |
| Lehrkraft | ![Eine Geschichte vorlesen](templates/efl-teacher.svg) | ![Im Gespräch genau hinhören](templates/daf-teacher.svg) | ![Farben auf der Palette](templates/fle-teacher.svg) |
| Folie | ![Den Treffpunkt finden](templates/efl-slide.svg) | ![Willkommen im Kurs](templates/daf-slide.svg) | ![Nachricht in der Schultasche](templates/fle-slide.svg) |

## Weitergabe

**S. Le Boulanger · Boulingua · [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/)**

Jede Zeichnung enthält die Namensnennung und Lizenz im sichtbaren unteren Rand. Bitte bei Weiterverwendung auf Quelle und Lizenz verweisen, Änderungen kennzeichnen und Bearbeitungen unter denselben Bedingungen teilen. Der [Lizenztext](LICENSE) liegt bei.

Beispiel für einen Bildnachweis mit Änderung

> [Winken zur Begrüßung](https://github.com/boulingua/illustrations/blob/v1.0.0/plates/001.svg) · S. Le Boulanger, Boulingua · [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/) · Sprechblasen ergänzt

## Prüfung der Ausgabe

Die aktuelle Ausgabe ordnet den je 240 Lernblättern für Deutsch, Englisch und Französisch eine Zeichnung zu. Das Verzeichnis dokumentiert den PDF-Prüfwert und die genaue Kursversion für alle 720 Einheiten.

Die Konturen der 254 Unterrichtsmotive wurden einzeln mit ihren Entstehungsunterlagen abgeglichen. Der Abgleich mit den 396 ursprünglichen Lernblättern prüfte die tatsächlich eingebetteten Bilddaten. Eine Sichtprüfung verglich Motiv, Körperhaltung, Gegenstände und Bildaufbau mit den bekannten Vorlagen. Sie kann eine Ähnlichkeit mit unbekannten Werken nicht ausschließen. Die SVG-Ausgabe ergänzt die Zeichnungen um eine Lizenzzeile. Für die Dateien und Zuordnungen lässt sich die technische Prüfung mit `python3 verify.py` wiederholen.
