# Syris Network — beheertoegang beveiligen

[Portfolio](../README.md)

## Vraagstuk
Alleen gatewayfiltering volstaat niet voor verkeer dat binnen hetzelfde netwerksegment blijft. Beheertoegang moet worden afgebakend zonder noodzakelijke diensten te verstoren.

## Aanpak
- Netwerksegmentatie combineren met toegangsbeleid op host- en dienstniveau.
- Alleen noodzakelijke beheerpaden en afhankelijkheden toestaan.
- Een tijdgebonden rollback instellen om te voorkomen dat een fout de beheerverbinding blijvend blokkeert.

## Vastgelegde controles — december 2026

| Controle | Historisch resultaat |
| --- | --- |
| SSH en webbeheer vanaf de toegestane bron | Toegestaan |
| Geteste beheerpoorten vanaf een andere client binnen hetzelfde segment | Geblokkeerd |
| Onafhankelijke monitoring | API, exporter en actieve webcontrole werkten |
| Opslag | SMB- en SNMP-controles geslaagd |

Het uitgangspunt is zowel een positief als een negatief testpad: toegestaan verkeer moet blijven werken terwijl het niet-bedoelde verkeer geweigerd wordt.

## Grenzen
Geselecteerde IPv4-paden zijn gecontroleerd, niet alle poorten, zones of adresfamilies. Applicatieauthenticatie blijft noodzakelijk. Breder interzone- en IPv6-onderzoek staat open. Geen penetratietest of volledige securityaudit.

Techniek: UniFi, VLAN's, Linux-firewallbeleid, rollback.
Zie [dienstspecifiek toegangspatroon](../voorbeelden/diensttoegang.md).
