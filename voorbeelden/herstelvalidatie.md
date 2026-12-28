# Herstelvalidatie

[Voorbeelden](README.md) · [Praktijkcase](../cases/backup-herstel.md)

Generiek validatiepatroon, geen productie-runbook.

1. Bevestig dat een vereiste back-up voltooid is en registreer de testgeneratie privé.
2. Verifieer de integriteit met het platformmechanisme; een verificatiefout betekent dat deze controle niet geslaagd is.
3. Herstel onder een tijdelijke identiteit in isolatie, nooit bovenop de actieve workload. Voorkom conflicten met bestaande systemen en diensten.
4. Controleer reconstructie, opstart, leesbaarheid, vereiste configuratie en feitelijke werking van de geselecteerde applicatie. Controleer ook dat productie niet gewijzigd is.
5. Bewaar afgebakend bewijs en ruim uitsluitend de expliciet voor de test bestemde tijdelijke instantie op nadat de herstelcontrole is voltooid.

| Bewijsniveau | Wat het bevestigt |
| --- | --- |
| Back-up voltooid | Job schreef gegevens |
| Verificatie geslaagd | Integriteitscontrole vond geen fouten |
| Restore geslaagd | Workload kon worden gereconstrueerd |
| Applicatiecontrole geslaagd | Geselecteerd applicatiegedrag werkte |

Een groen resultaat op één niveau vervangt de andere niveaus niet.
