# Syronix Labs — Linux en infrastructuurbeheer

Ik werk in de objectbeveiliging en zoek een **juniorfunctie of leerwerktraject in Linux- en infrastructuurbeheer**. In mijn eigen lab oefen ik met Linux, virtualisatie, netwerken en automatisering.

Bij een storing onderzoek ik waar het misgaat en hoe ik kan controleren of de oplossing werkt. Een voorbeeld uit mijn lab is een [meldingstest die een actief alarm miste](cases/storingsdiagnose.md). Met hulp van AI heb ik de verwerking van de testuitvoer hersteld. Daarna heb ik drie keer uitval en herstel getest.

## Praktijkcases

| Vraagstuk | Vastgelegd resultaat |
| --- | --- |
| [Linux en Samba — hoe blijven nieuwe bestanden leesbaar na een migratie?](cases/bestandsservice.md) | Samba verhuisde naar een eigen LXC. Na herstel van de toegangsrechten kon de applicatie de nieuwe bestanden lezen. |
| [Monitoring — waar valt een verbinding uit?](cases/monitoring.md) | Op zes netwerk-, DNS- en HTTPS-paden zijn zowel de storingsmelding als de herstelmelding gecontroleerd. |
| [Back-up — werkt de applicatie na herstel?](cases/backup-herstel.md) | Een VM is geïsoleerd hersteld vanuit een versleutelde back-up. De VM startte op en de SQLite- en applicatiecontroles slaagden. |
| [Netwerkbeheer — welke verbindingen moeten blijven werken?](cases/beheertoegang.md) | Toegestane en geweigerde beheerverbindingen zijn getest, samen met de benodigde toegang voor monitoring en opslag. |
| [Ansible — hoe controleer je services zonder ze te wijzigen?](cases/automatisering.md) | De statuscontrole via een account zonder sudo rapporteerde drie geslaagde taken, zonder wijzigingen of fouten. |
| [Storingsdiagnose — zat de fout in het alarm of in de test?](cases/storingsdiagnose.md) | Na de correctie van de test herkende deze bij drie opeenvolgende proeven de bijbehorende storings- en herstelmelding. |

[Technische voorbeelden](voorbeelden/README.md) met twee Prometheus-fragmenten en checklists voor toegangsbeheer en herstel.

## Werkwijze en reikwijdte

De cases vatten vastgelegde labtests uit september tot en met december 2026 samen. Bij elke case staat wat is gecontroleerd en welke vragen openblijven. De codes verwijzen naar mijn testregistraties. De historische resultaten geven geen actuele systeemstatus. De tests zijn voor dit portfolio niet onafhankelijk herhaald.

Ik gebruik AI bij onderzoek, scripts, diagnose en documentatie. Bij de storingstest beschrijf ik welke stappen ik zelf uitvoerde en waar AI hielp. Bij oudere tests is mijn precieze bijdrage niet per stap vastgelegd.

## Ontwikkelrichting

Ik wil doorgroeien naar **Linux Infrastructure & Automation Engineer**, met **Infrastructure Security & Reliability** als beoogde specialisatie. Mijn langetermijndoel is **Secure Platform Engineer**.
