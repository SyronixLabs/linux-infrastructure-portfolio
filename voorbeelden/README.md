# Technische voorbeelden

[Portfolio](../README.md)

Deze voorbeelden zijn afgeleid van bestaande geanonimiseerde referentiepatronen in Syronix Labs; ze bevatten geen productieconfiguratie. Ze zijn bedoeld om een ontwerpbeslissing of testcriterium te verduidelijken. Elk voorbeeld beschrijft één onderdeel. Een volledige installatie met deze fragmenten is niet getest.

- [Dienstspecifieke netwerktoegang](diensttoegang.md) — beperk toegang tot noodzakelijke diensten, test ook geweigerd verkeer.
- [Herstelvalidatie](herstelvalidatie.md) — onderscheid back-up, verificatie, restore en applicatiecontrole.
- [Actieve HTTP-probe met Blackbox Exporter](blackbox-probe.yml) — fragment voor Prometheus; dummydoel en afzonderlijk te configureren exporter/module.
- [Node Exporter scrape](node-exporter-target.yml) — fragment voor Prometheus; dummydoel, geen volledige monitoringconfiguratie.

De YAML-fragmenten zijn afzonderlijke voorbeelden. Voeg ze niet als dubbele scrape_configs-sleutels samen. Namen onder example.internal zijn documentatieplaceholders. Pas adressen, authenticatie, TLS, toegangsbeleid en modules uitsluitend in een eigen private testomgeving aan. Voer geen productie-ingrepen uit op basis van deze fragmenten.
