# Syris Backup — herstelvalidatie

[Portfolio](../README.md)

## Vraagstuk
Een geslaagde back-uptaak zegt niet automatisch dat een toepassing weer bruikbaar kan worden gemaakt.

## Aanpak
De versleutelde back-up is geverifieerd en teruggezet naar een tijdelijke, geïsoleerde VM. De actieve VM bleef behouden. Daarna zijn het opstarten, de integriteit van de database en de werking van de applicatie apart gecontroleerd.

## Vastgelegde controle — REC-01, 21 oktober 2026

| Controle | Historisch resultaat |
| --- | --- |
| Versleutelde VM-back-up geverifieerd | Geslaagd |
| Tijdelijke VM hersteld | Geslaagd |
| Opstart en SQLite-integriteit | Geslaagd |
| Geselecteerde applicatiecontroles | Geslaagd |
| Tijdelijke test-VM | Na test verwijderd |

Bij een afzonderlijke LXC-test zijn verificatie en een geïsoleerde restore geslaagd. Die test zegt niets over het herstel van de [gemigreerde Samba-container](bestandsservice.md).

## Grenzen
Op 8 december 2026 viel een ander back-uppad uit (REC-02). Daarna lukte het om een archief te maken en de checksum te controleren, terwijl het alarm nog actief werd gemeld. De controle van dat archief liet dus open of de storing volledig was verholpen. De actuele beschikbaarheid van het afzonderlijke PBS-platform en de hersteltijd van de hele omgeving zijn niet vastgesteld.

Techniek: Proxmox Backup Server, integriteits- en applicatiecontroles.
Zie [herstelvalidatiepatroon](../voorbeelden/herstelvalidatie.md).
