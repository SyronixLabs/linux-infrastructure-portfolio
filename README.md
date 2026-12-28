# Syronix Labs · Linux en netwerkbeheer

Ik werk in de objectbeveiliging en zoek een **juniorfunctie of leerwerktraject in Linux- en infrastructuurbeheer**. In mijn eigen lab oefen ik met storingen, toegangsrechten en herstel. Daarbij kijk ik ook naar wat een gebruiker of applicatie na een wijziging nog kan doen.

[Architectuur](architectuur/README.md) · [Testresultaten](testresultaten/README.md) · [Technische voorbeelden](voorbeelden/README.md)

## Het alarm was er. Waarom miste de test het?

Tijdens een proef op Debian stonden de storing en het herstel allebei in de log. Toch rapporteerde de test dat de melding ontbrak. Docker Compose had een onzichtbare tekenreeks vóór de JSON gezet. Daardoor kon de test de regels niet lezen.

AI hielp bij de diagnose en de aanpassing van de test. Ik voerde de correctie uit in het lab. Daarna heb ik **drie keer uitval en herstel getest**. Elke keer hoorde de herstelmelding bij hetzelfde alarm en werkte de demoservice weer.

[Lees de diagnose](cases/storingsdiagnose.md) · [Probeer de Python-demo](demo/README.md) · [Bekijk de tests](demo/test_meldingen.py)

## Vijf andere vragen uit mijn lab

| Praktijkvraag | Vastgelegd resultaat |
| --- | --- |
| [Waarom kon de applicatie oude bestanden wel lezen en nieuwe niet?](cases/bestandsservice.md) | Na herstel van de toegangsrechten en de overerving kon de applicatie ook nieuwe bestanden lezen. |
| [Wie mag de virtualisatiehost beheren?](cases/beheertoegang.md) | De beheerverbinding werkte vanaf de toegestane bron. De geteste poorten bleven voor een andere client in hetzelfde segment geblokkeerd. |
| [Waar valt de verbinding uit?](cases/monitoring.md) | Bij zes storingsscenario’s met zeven probes zijn de meldingen voor uitval én herstel gecontroleerd. |
| [Werkt de applicatie na een restore?](cases/backup-herstel.md) | Na een geïsoleerde VM-restore zijn het opstarten, de SQLite-database en de applicatie afzonderlijk gecontroleerd. |
| [Kan Ansible de status uitlezen zonder sudo?](cases/automatisering.md) | Drie taken slaagden. Ansible rapporteerde nul wijzigingen en nul fouten. |

## Hoe het lab is ingericht

Op Proxmox VE draaien virtuele machines en Linux-containers. De monitoring draait op aparte hardware. Zo kan ik bij een storing vanaf een ander systeem kijken of een dienst bereikbaar is. De testomgeving zelf draait op de virtualisatiehost.

Bij [Syris Sentinel](cases/monitoring.md) combineer ik systeemmetingen met actieve controles. Bekijk de voorbeelden voor [Node Exporter](voorbeelden/node-exporter-target.yml) en [Blackbox Exporter](voorbeelden/blackbox-probe.yml).

## Eigen bijdrage en ontwikkeling

Ik gebruik AI bij onderzoek, scripts, diagnose en documentatie. De casus over de meldingstest beschrijft mijn eigen uitvoering. De Python-demo is achteraf door AI gemaakt met fictieve gegevens. Bij oudere labproeven is de taakverdeling niet overal per stap vastgelegd.

Ik wil doorgroeien naar **Linux Infrastructure & Automation Engineer**, met nadruk op beveiliging en betrouwbaarheid. Mijn langetermijndoel is Secure Platform Engineer.
