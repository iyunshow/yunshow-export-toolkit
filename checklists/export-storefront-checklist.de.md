# Prüfliste für B2B-Exportwebsites und Anfrageannahme (6 Dimensionen)

> [English](./export-storefront-checklist.en.md) · [简体中文](./外贸独立站上线与询盘承接自检清单.md) · **Deutsch** · [Español](./export-storefront-checklist.es.md)
> Kostenfreier interaktiver 12-Punkte-Selbsttest (lokal im Browser): https://global.iyunshow.com/audit/self-check/

Prüfen Sie Ihren internationalen Webauftritt vor Messeauftritten, Kampagnen oder Direktansprache anhand der sechs Nachweiskriterien, die Einkaufsleiter und Ingenieure im DACH- und EU-Raum als Erstes kontrollieren.

## 1. Produktdefinition & Technische Spezifikationen

- [ ] Produktseiten nennen Baureihen, Werkstoffgüten (z. B. 1.4404 / AISI 316L, EN AW-6061), Toleranzklassen und Einsatzbereiche in fachgerechter Sprache.
- [ ] Technische Datenblätter (PDF) stehen direkt zum Download bereit — ohne unnötige Formularhürden.
- [ ] Richtwerte zu Mindestbestellmengen (MOQ), Musterdurchlaufzeiten und Serienvorlauf sind klar ausgewiesen (verbindliche Kalkulation nach Zeichnungsprüfung).

## 2. Nachweisbare Fertigungskompetenz & Unternehmensidentität

- [ ] Authentische Aufnahmen von Fertigungslinien, Bearbeitungszentren, Mess- und Prüflaboren (KMG, Spektrometer, Druckprüfstand) sowie Exportverpackung ersetzen generische Stockfotos.
- [ ] Impressum/Footer und Unternehmensseite zeigen den vollständigen juristischen Firmennamen, Standort und eine Unternehmens-Domain-E-Mail.
- [ ] Klare Leistungsgrenzen benennen abgedeckte Fertigungsverfahren und Ausschlüsse, um unpassende Streuanfragen zu vermeiden.

## 3. Normen, Zertifikate & Compliance-Nachweise

- [ ] Marktrelevante Nachweise — CE, ISO 9001, Werkstoffprüfzeugnis EN 10204 3.1, IATF 16949, UL/CSA, PED/DGRL oder MDR — sind produktspezifisch einsehbar.
- [ ] Zertifikatsnummern, Prüfstellen und Geltungsbereiche stimmen nachweislich mit dem Fertigungsbetrieb überein.

## 4. Zeitzonenübergreifende Erstreaktion & Bedarfsklärung

- [ ] Besucher aus Europa oder Nordamerika erhalten auch außerhalb asiatischer Bürozeiten eine strukturierte Erstführung statt einer leeren Offline-Meldung.
- [ ] Die Erfassung klärt Werkstoff, Zeichnungsstand, Jahresbedarf, Zielhafen und Normenanforderungen vor der Übergabe an den Vertrieb.
- [ ] Übergabeprotokolle trennen eindeutig zwischen Käuferangaben und kaufmännischen bzw. technischen Punkten mit Freigabepflicht durch Fachpersonal.

## 5. RFQ-Formularführung & Mobile Nutzbarkeit

- [ ] Das zentrale Anfrageformular beschränkt Pflichtfelder auf maximal sechs Angaben und erlaubt Spezifikations- oder Zeichnungshinweise.
- [ ] Getestet bei 390 px Mobilbreite ohne horizontalen Überlauf, mit gut lesbaren Bedienelementen und klarer Eingangsbestätigung.
- [ ] Eingegangene Anfragen landen in einer einheitlichen Übergabestruktur (siehe `templates/rfq-handover-checklist-de.xlsx`).

## 6. Auffindbarkeit & E-Mail-Zustellbarkeit

- [ ] Alle Kernseiten verfügen über eindeutige `<title>`-Tags, Meta-Beschreibungen, Canonical-URLs und eine aktuelle `sitemap.xml`.
- [ ] Zügige Ladezeiten aus europäischen Netzen, gültiges TLS-Zertifikat und fehlerfreie Medieninhalte.
- [ ] Für die Antwort-Domain sind SPF, DKIM und DMARC sauber konfiguriert, damit Angebote nicht im Spamfilter der Einkaufsabteilung landen.

---

Die vollständige 100-Punkte-Bewertungsmatrix, Branchenfragenkataloge für 6 Sektoren und das Offline-Bewertungs-CLI finden Sie in [`iyunshow/b2b-storefront-rfq-playbook`](https://github.com/iyunshow/b2b-storefront-rfq-playbook).
