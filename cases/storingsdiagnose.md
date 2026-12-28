# Development Lab — waarom miste de test een actief alarm?

[Terug naar het portfolio](../README.md)

## Symptoom

Tijdens een gecontroleerde storing in mijn Debian- en Docker-lab zag ik een actief alarm, maar de test meldde dat het bijbehorende webhookbericht ontbrak. Een eerdere controle liet zien dat de ontvanger bereikbaar was. Daarmee was nog niet vastgesteld dat de test het juiste bericht herkende.

## Diagnose en herstel

Bij inspectie van de uitvoer bleken zowel de storingsmelding (`firing`) als de herstelmelding (`resolved`) aanwezig. Ze hadden dezelfde identificatiecode, de *fingerprint*. Docker Compose zette ANSI-besturingstekens vóór de JSON-regels. Daardoor kon de test de berichten niet inlezen.

AI hielp bij de diagnose en de aanpassing van de parser. Na een back-up met checksumcontrole heb ik de correctie in het lab uitgevoerd en de proef drie keer herhaald.

## Testresultaat op 12 december 2026 · LAB-03

Alle drie de opeenvolgende tests slaagden. Per test zijn vier punten gecontroleerd.

1. De storingsmelding kwam binnen.
2. De herstelmelding had dezelfde fingerprint.
3. De demoservice werkte weer.
4. De alarmconditie was opgeheven.

## Wat ik hiervan leerde

Bij een mislukte meldingstest wil ik eerst de oorspronkelijke uitvoer vergelijken met wat de test leest. In deze proef zat de fout in de verwerking van die uitvoer. De uitkomst geldt voor de geteste meldingsketen in het lab.

Een afzonderlijke softwareproefversie doorstond de functionele controles, maar haalde de verplichte beveiligingscontroles niet. Die versie is niet uitgebracht.

**Techniek** · Debian, Docker Compose, Prometheus, Alertmanager, JSON en end-to-endtests.
