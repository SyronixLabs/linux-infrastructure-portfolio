# Dienstspecifieke netwerktoegang

[Voorbeelden](README.md) · [Praktijkcase](../cases/beheertoegang.md)

Generiek, leverancier-onafhankelijk ontwerp. Geen export van een firewallconfiguratie.

| Veld | Representatief voorbeeld |
| --- | --- |
| Bron | trusted-clients |
| Doel | application-host |
| Protocol | TCP |
| Doelpoort | application-port (placeholder) |
| Bereik | Alleen de vereiste dienst |
| Retourverkeer | Stateful retourverkeer volgens het firewallplatform |

1. Breng de dienstafhankelijkheid in kaart.
2. Beperk doel, protocol en poort tot die afhankelijkheid.
3. Scheid toepassings- en beheertoegang.
4. Borg retourverkeer zonder brede omgekeerde toestemmingsregels.
5. Test dat de noodzakelijke applicatie bereikbaar is, dat niet-benodigde doelen en beheerpaden geweigerd blijven en dat de wijziging omkeerbaar is.

Dit patroon is geen volledige firewallpolicy. Controleer volgorde, bestaande regels, IPv6, logging, authenticatie en terugvalmogelijkheden in de eigen omgeving.
