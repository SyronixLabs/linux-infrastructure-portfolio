# Wat is er getest?

[Portfolio](../README.md) · [Architectuur](../architectuur/README.md) · [Afzonderlijke Python-demo](../demo/README.md)

Deze samenvatting komt uit labregistraties van 2026. De codes verwijzen naar de oorspronkelijke privéregistraties. De waarnemingen gelden voor de genoemde testmomenten. De historische proeven zijn voor dit portfolio niet opnieuw uitgevoerd.

| Proef | Waarneming | Wat blijft open? |
| --- | --- | --- |
| [6 okt · OBS-02](../cases/monitoring.md) | Zeven probes, zes storingsscenario’s. Bij elk scenario zijn uitval en herstel gemeld. | Werkt de keten ook na een volledige herbouw? |
| [21 okt · REC-01](../cases/backup-herstel.md) | Een tijdelijke VM startte na herstel. SQLite en de applicatie doorstonden de controles. | Hoe lang duurt herstel van de hele omgeving? |
| [22 okt · AUT-01](../cases/automatisering.md) | Ansible rapporteerde drie geslaagde taken zonder wijzigingen. | De proef was beperkt tot statuscontroles. |
| [8 dec · REC-02](../cases/backup-herstel.md) | Na uitval van een ander back-uppad lukten archiefaanmaak en checksumcontrole. Het alarm was toen nog actief. | Waren het doel én de alarmstatus daarna blijvend hersteld? |
| [9 dec · FIL-01](../cases/bestandsservice.md) | Na herstel van de rechten kon de applicatie nieuwe bestanden in beide geteste bibliotheken lezen. | Een restore inclusief extern gekoppelde bestanden. |
| [10 dec · LAB-02](../cases/storingsdiagnose.md) | De ontvanger was bereikbaar. Een latere controle vond de verwachte melding niet. | Was de melding zoek of las de controle de uitvoer verkeerd? |
| [12 dec · LAB-03](../cases/storingsdiagnose.md) | Na correctie van de parser slaagden drie opeenvolgende uitval- en herstelproeven. | De proeven betroffen één demoservice. |
| [December · beheertoegang](../cases/beheertoegang.md) | Geselecteerde beheerverbindingen zijn toegestaan of geblokkeerd zoals bedoeld. Monitoring en opslag bleven bereikbaar op de geteste paden. | Bredere controle tussen zones en van IPv6. |

## Wanneer is een herstel geslaagd?

Bij REC-01 heb ik gegevens over het opstarten én de werking van de toepassing. Bij REC-02 lukte één stap weer, terwijl de melding nog actief was. Daarom houd ik de uitkomst van de back-uptaak, de bereikbaarheid van de opslag en de alarmstatus apart bij de beoordeling.

[Checklist voor een herstelproef](../voorbeelden/herstelvalidatie.md)
