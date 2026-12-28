# Syris Sentinel — monitoring en diagnose

[Portfolio](../README.md)

## Vraagstuk
Wanneer monitoring afhankelijk is van hetzelfde platform als de bewaakte workloads, kan juist tijdens een storing zichtbaarheid wegvallen.

## Aanpak
De monitoring is buiten de primaire computehost geplaatst. Metrics tonen geselecteerde systeemcondities, actieve probes testen bereikbaarheid, logs ondersteunen de diagnose en meldingen maken uitval en herstel zichtbaar.

## Vastgelegde controles in 2026
- Op 6 oktober zijn zes storingsscenario’s met zeven diagnostische probes getest (OBS-02). De controles bestreken de lokale gateway, DNS-transport via de gateway, interne en externe naamomzetting, de internetverbinding en HTTPS/TLS. Per scenario zijn de storingsmelding en de bijbehorende herstelmelding gecontroleerd.
- Bij een afzonderlijke opslagmeting op 23 september slaagden alle tien geplande meetopvragingen (scrapes) in tien minuten.
- Bij een gecontroleerde uitval van een exporter zijn de storings- en herstelmelding gecontroleerd. Ook het onderdrukken van dubbele meldingen is getest.
- Bij een aparte herstelproef werkte het geteste endpoint na de reparatie weer. Een bewust gestopte container bleef gestopt.

Een succesvolle scrape is niet hetzelfde als bereikbaarheid van elke applicatie. Meldingen over een storing en het herstel ervan zijn afzonderlijke controlepunten.

## Grenzen
De proeven leveren geen doorlopend uptimecijfer op. Herstel na een volledige herbouw en aanvullende storingsscenario’s zijn nog openstaande tests.

Techniek: Linux, Prometheus, Grafana, Alertmanager, actieve probes.
Zie [representatieve Prometheus-probepatronen](../voorbeelden/README.md).
