# Waarom miste de meldingstest een alarm?

[Portfolio](../README.md) · [Oorspronkelijke labproef LAB-03](../cases/storingsdiagnose.md)

Deze offline demo laat één detail van de storing zien. Een logregel lijkt in de terminal met een JSON-object te beginnen. In de tekenreeks staat echter eerst het besturingscommando `ESC[2K`. De JSON-parser stopt daardoor al bij het eerste teken.

## Zelf uitvoeren

Open de hoofdmap van een lokale kopie van deze repository. De demo gebruikt alleen de standaardbibliotheek van Python. De code is in een aparte testomgeving getest met Python 3.12 en 3.13. Je hebt geen netwerkverbinding, containers of beheerdersrechten nodig.

```sh
python3 -B demo/meldingen.py
python3 -B -m unittest discover -s demo -v
```

De eerste opdracht laat het verschil zien met dezelfde twee berichten.

```text
Voor correctie  | JSON geweigerd op positie 0
Na correctie    | firing -> resolved | demo-01
```

De tweede opdracht voert acht tests uit. De verwachte afsluiting is `OK`.

## Wat gebeurt er in de code?

1. [Het script](meldingen.py) leest [twee verzonnen berichten](meldingen.txt) en zet in het geheugen dezelfde besturingsreeks voor beide regels.
2. De eerste leespoging loopt vast. Daarna verwijdert het script uitsluitend de bekende reeks aan het begin van de regel.
3. De controle verwacht één storing en daarna één herstel met dezelfde identificatiecode. Een herstelmelding voor een ander alarm mag de test niet laten slagen.

In [de negatieve tests](test_meldingen.py) kun je ook zien wat er gebeurt bij een onbekende voorlooptekst, beschadigde JSON, een ontbrekend bericht of een omgekeerde volgorde.

## Herkomst

Deze kleine reconstructie is voor het portfolio door AI geschreven en in een aparte testomgeving uitgevoerd. Het invoerformaat is vereenvoudigd tot twee velden per regel. De demo test uitsluitend het lezen en koppelen van deze twee berichten. De oorspronkelijke proef in het lab controleerde ook de bezorging, de demoservice en de alarmstatus.
