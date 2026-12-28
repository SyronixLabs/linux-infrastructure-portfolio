# Het alarm was actief. Waarom vond de test geen bericht?

[Portfolio](../README.md) · [Python-demo](../demo/README.md) · [Testresultaten](../testresultaten/README.md)

In een Debian-VM met Docker Compose liet ik een demoservice gecontroleerd uitvallen. Prometheus liet een actief alarm zien. De test die de bezorging moest bevestigen, meldde dat het bijbehorende webhookbericht ontbrak.

## De fout lokaliseren

| Controle | Wat bleek? |
| --- | --- |
| Reageerde de ontvanger? | Op 10 december gaf de lokale ontvanger HTTP 200 terug (LAB-02). Dat bevestigde bereikbaarheid. De bezorging van een specifiek alarm moest nog worden gecontroleerd. |
| Stonden de berichten in de log? | Zowel de storing (`firing`) als het herstel (`resolved`) stond in de uitvoer. De identificatiecode, de *fingerprint*, kwam overeen. |
| Wat las de test? | Vóór de JSON-regels stond de besturingsreeks `ESC[2K`. De JSON-parser kon de regels daardoor niet verwerken. |

## Correctie en controle op 12 december 2026 · LAB-03

AI hielp bij het onderzoeken van de loguitvoer en de aanpassing van de parser. Na een back-up met checksumcontrole voerde ik de correctie uit in de testomgeving. Ik herhaalde de proef drie keer.

Bij alle drie de proeven kwam de storingsmelding binnen, volgde een herstelmelding met dezelfde fingerprint, werkte de demoservice weer en was het alarm opgeheven.

## Wat ik hiervan leerde

Bij een volgende mislukte meldingstest vergelijk ik eerst de oorspronkelijke logregels met de invoer van de test. Daarmee kan ik een fout in de verwerking onderscheiden van een probleem bij de bezorging.

[De offline demo](../demo/README.md) maakt de leesfout zichtbaar met twee fictieve berichten. De demo is door AI gemaakt voor dit portfolio. De drie proeven hierboven komen uit mijn eerdere labregistratie.

De drie geslaagde proeven gelden alleen voor deze labopstelling. Een afzonderlijke softwareversie is niet uitgebracht omdat de vereiste beveiligingscontroles niet slaagden.

**Techniek** · Debian, Docker Compose, Prometheus, Alertmanager en JSON.
