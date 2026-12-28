# Syris Automation — servicestatus op afstand controleren

[Terug naar het portfolio](../README.md)

## Vraagstuk

Voor onderhoud wil ik weten in welke staat een service verkeert, zonder tijdens de controle pakketten bij te werken, configuraties te wijzigen of services te herstarten.

## Aanpak

Semaphore startte een Ansible-workflow voor alleen-lezen statuscontroles via SSH. De workflow gebruikte een eigen account zonder sudo-rechten. Bij de toegangscontrole was de toegestane bestemming bereikbaar en werd een verbinding met een geselecteerde andere bestemming geweigerd.

## Testresultaat op 22 oktober 2026 · AUT-01

De vastgelegde Ansible-samenvatting voor de statuscontrole luidde als volgt.

```text
ok=3
changed=0
unreachable=0
failed=0
```

Ansible rapporteerde drie geslaagde taken, zonder wijzigingen, onbereikbare hosts of mislukte taken. In december is daarnaast een lokale onderhoudscontrole vastgelegd voor onder meer beschikbare updates en de noodzaak van een herstart.

## Reikwijdte

Deze controles geven inzicht in de status van systemen. Automatische patching, configuratie-uitrol en het beheer van een groot aantal systemen vielen buiten de test.

**Techniek** · Ansible, Semaphore en SSH.
