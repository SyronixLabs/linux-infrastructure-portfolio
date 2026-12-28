# Samba migreren naar een eigen Linux-container

[Terug naar het portfolio](../README.md)

## Vraagstuk

Samba draaide rechtstreeks op de hypervisor. Ik wilde de bestandsdienst scheiden van het beheer van de virtualisatieomgeving en tegelijk de toegang tot de bestaande bestanden behouden.

## Aanpak

Samba verhuisde naar een eigen unprivileged LXC. Alleen de benodigde opslag werd gekoppeld. De gebruikers-ID van de service werd afgestemd op de bestaande bestandsrechten. SMB-versleuteling en ondertekening waren verplicht.

Bestaande bestanden waren leesbaar, maar nieuwe mappen erfden niet alle benodigde rechten. Na een back-up van de toegangsregels zijn zowel de bestaande als de standaardrechten (POSIX ACL’s) hersteld. De controle bestond uit nieuwe bestanden en mappen aanmaken via SMB en nagaan of de applicatie ze vervolgens kon lezen.

## Testresultaat op 9 december 2026 · FIL-01

| Controle | Waarneming |
| --- | --- |
| Bestanden maken en bewerken vanaf een Windows-client | Geslaagd |
| Beveiliging van de geteste SMB-sessie | SMB 3.1.1 met versleuteling en ondertekening |
| Leestoegang en rechtenovererving | Gecontroleerd in beide geteste bibliotheken |
| Normale herstart | Samba luisterde weer op de bedoelde adressen |
| Oude service op de hypervisor | Uitgeschakeld, geen actieve luisterpoorten van die service waargenomen |

## Vervolg

Een volledige herstelproef vraagt om meer dan de container alleen. De extern gekoppelde bestanden vallen buiten de containerback-up. In deze case zijn de eerste geslaagde back-up en restore van de nieuwe container, apart herstel van externe data en opstart bij ontbrekende opslag nog niet aangetoond.

**Techniek** · Linux, LXC, Samba, SMB en POSIX ACL’s.
