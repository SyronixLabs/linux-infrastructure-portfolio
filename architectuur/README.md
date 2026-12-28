# Wat blijft er zichtbaar als een systeem uitvalt?

[Portfolio](../README.md) · [Resultaten van de labproeven](../testresultaten/README.md)

Mijn monitoring draait op aparte hardware. De virtuele testomgeving deelt juist de host met andere systemen. Dat verschil bepaalt waar ik bij een storing nog waarnemingen kan doen.

```mermaid
flowchart TB
    subgraph host["Proxmox VE"]
        services["Virtuele machines en containers"]
        lab["Testomgeving in een VM"]
    end
    sentinel["Syris Sentinel"] -->|Meet bereikbaarheid| services
    services -->|Lezen en schrijven| data["Gekoppelde opslag"]
    backup["Back-up van een VM"] -->|Herstelproef| tijdelijk["Tijdelijke VM"]
```

Het schema toont de rollen uit de proeven. De pijlen beschrijven de controles en afhankelijkheden. De fysieke netwerkindeling en adressen zijn weggelaten.

## Waarom deze indeling?

**Monitoring buiten de host.** Als de virtualisatiehost uitvalt, vallen ook de gastmachines daarop weg. Vanaf een afzonderlijk systeem kan een probe die uitval zichtbaar maken, zolang onder meer stroom en netwerk beschikbaar blijven. [Bij de netwerkproeven](../cases/monitoring.md) zijn zes storingsscenario’s gecontroleerd. Een complete uitval van de locatie valt daarbuiten.

**Bestanden buiten de container.** De [Samba-container](../cases/bestandsservice.md) gebruikt gekoppelde opslag. Bij herstel zijn dus ook de bestanden, gebruikerskoppelingen en toegangsrechten nodig. De [geslaagde VM-restore](../cases/backup-herstel.md) betrof een ander systeem. Een volledige herstelproef van de nieuwe bestandsdienst staat nog open.

**Toegang per taak.** Bij [Syris Network](../cases/beheertoegang.md) vul ik de segmentatie aan met filtering op de host. Verkeer binnen hetzelfde segment kan de gateway overslaan. [Syris Automation](../cases/automatisering.md) gebruikte voor de statuscontrole een apart account zonder sudo. De twee proeven beantwoorden verschillende vragen over bereikbaarheid en bevoegdheden.

**Testen in een VM.** In de [testomgeving](../cases/storingsdiagnose.md) kon ik een demoservice gecontroleerd laten uitvallen. Bij uitval van de host valt ook deze testomgeving weg.
