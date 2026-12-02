# Data sources, licences and attribution

This repository redistributes timetable data only after the source and applicable reuse terms have been checked. The licence of each dataset remains the licence stated by its original publisher.

## Luxembourg — LU

- Publisher: Administration des transports publics.
- Dataset: [Public transport schedules and stops (GTFS)](https://data.public.lu/en/datasets/horaires-et-arrets-des-transport-publics-gtfs/).
- Licence: [Creative Commons Attribution 4.0 International (CC BY 4.0)](https://creativecommons.org/licenses/by/4.0/).
- The dataset is multimodal; only rail services are exposed in the railway timetable.
- Attribution: **Source: Administration des transports publics – Open Data – [dataset update date]**.

## Belgium — BE

- Publisher: NMBS-SNCB, via the [Belgian Mobility Open Data Portal](https://data.belgianmobility.io/en/data.html).
- Download: [NMBS-SNCB GTFS static feed](https://opendata-discovery-gtfs-static.api.production.belgianmobility.io/api/gtfs/feed/nmbssncb/static).
- Licence: [Creative Commons Attribution 4.0 International (CC BY 4.0)](https://data.belgianmobility.io/en/terms.html).
- Required attribution: **Source: NMBS-SNCB – Open Data – [dataset update date]**.

## Netherlands — NL

- Publisher: OVapi / NDOV-loket.
- Download: [Current national OVapi GTFS](https://gtfs.ovapi.nl/nl/gtfs-nl.zip).
- The source is multimodal and approximately 278 MB. The pipeline reduces it to rail-only routes, trips, stop times, stations and related service data before publication.
- Licence: [CC0 1.0](https://data.ndovloket.nl/LICENTIE-CC0.TXT).
- Scope: multiple Dutch passenger rail operators, not buses or other non-rail modes.
- Source note: **Data source: OVapi / NDOV-loket (CC0 1.0).**

## Finland — FI

- Publisher: Fintraffic / Digitraffic.
- Download: [Passenger train GTFS](https://rata.digitraffic.fi/api/v1/trains/gtfs-passenger.zip).
- Source information: [Digitraffic railway data](https://www.digitraffic.fi/en/railway-traffic/).
- Licence: [Creative Commons Attribution 4.0 International (CC BY 4.0)](https://creativecommons.org/licenses/by/4.0/).
- Attribution: **Source: Fintraffic / Digitraffic – CC BY 4.0.**

## Greece — GR

- Publisher/source: Hellenic Train and associated feed contributors, distributed through the Transitland feed mirror.
- Dataset: [Hellenic Train GTFS](https://www.transit.land/data/feeds/f-hellenic~train~gr).
- Download: [Current GTFS mirror](https://jbb.ghsq.de/gtfs/gr-hellenic-train.gtfs.zip).
- Licence: [Open Database License 1.0 (ODbL 1.0)](https://opendatacommons.org/licenses/odbl/1-0/).
- The aggregate source lists Hellenic Train and ferry operators; the website exposes rail services only.
- Attribution: **Source: Hellenic Train and associated feed contributors via Transitland; ODbL 1.0.**

## North Macedonia — MK

- Publisher/source: [North Macedonia Railways Transport (MŽT) GTFS project](https://github.com/deryclem/gtfs-north-macedonia).
- Download: [GTFS ZIP](https://raw.githubusercontent.com/deryclem/gtfs-north-macedonia/main/gtfs-north-macedonia.zip).
- Repository licence: [CC0 1.0](https://creativecommons.org/publicdomain/zero/1.0/).
- Courtesy source note: **Source: North Macedonia Railways Transport (MŽT) GTFS project (CC0 1.0).**

## Pending review — not mirrored

- **France (FR):** SNCF Voyageurs GTFS is available under ODbL 1.0 plus specific National Access Point conditions. The special conditions include a republication obligation for certain derived databases. This source is not enabled for mirroring until the applicable treatment is confirmed. [Dataset](https://transport.data.gouv.fr/datasets/horaires-sncf) · [ODbL conditions](https://doc.transport.data.gouv.fr/le-point-d-acces-national/cadre-juridique/conditions-dutilisation-des-donnees/licence-odbl).
- **Romania (RO):** the current multi-operator feed is not enabled until redistribution rights for every underlying operator dataset are confirmed.
- **Croatia (HR):** the public HŽPP feed is not enabled until a clear redistribution licence is confirmed.
- **Türkiye (TR):** the MIT licence of the GTFS generator does not automatically license the underlying TCDD timetable data; source terms must be confirmed.

## Bulgaria — BG

Bulgaria is intentionally excluded from this repository. The website continues to use its separate BGNAP/BDZ integration and independent cache.

## Attribution and integrity rules

- Keep each country's source, licence and attribution attached to that country's dataset.
- Do not assume one country's licence applies to another country's data.
- Do not mark a dataset as published until its source archive has been downloaded and validated.
- Record retrieval timestamp, source update date, service period, SHA-256 checksum and release asset name in `manifest.json`.
- Preserve source attribution when redistributing CC BY datasets.


## Slovenia — SI

- Publisher/data owner: DUJPP – Družba za upravljanje javnega potniškega prometa.
- Current national dataset: [Timetables (GTFS), metadata](https://nap.si/en/datasets_details?id=8db7cc40-3770-d834-5e15-81a0a7763f58).
- Download: [DUJPP national GTFS](https://dujpp.si/gtfs/dujpp-ijpp.zip).
- Licence: [Creative Commons Attribution-ShareAlike 4.0 International (CC BY-SA 4.0)](https://creativecommons.org/licenses/by-sa/4.0/).
- The national feed includes scheduled rail and bus services. The pipeline retains rail routes, trips, stops and stop times only.
- Attribution: **Source: DUJPP – National Timetables (GTFS), Slovenia – CC BY-SA 4.0.**

## Austria — AT

- Publisher: ÖBB-Personenverkehr AG.
- Dataset: [ÖBB GTFS Fahrplan](https://data.oebb.at/de/datensaetze~soll-fahrplan-gtfs~).
- Current 2026 archive: [GTFS_Fahrplan_2026.zip](https://static.web.oebb.at/open-data/soll-fahrplan-gtfs/GTFS_Fahrplan_2026.zip).
- Licence: [Creative Commons Attribution 4.0 International (CC BY 4.0)](https://creativecommons.org/licenses/by/4.0/).
- The current published 2026 timetable covers 14 December 2025 through 12 December 2026. It includes ÖBB passenger services and selected additional operators, not every Austrian operator.
- The pipeline retains rail services only and rejects a feed after its service period expires.
- Attribution: **Source: ÖBB-Personenverkehr AG – GTFS Fahrplan – CC BY 4.0.**

## Serbia — RS (pending permission)

- Source: Srbija Voz timetable data, generated as GTFS by the community project [vekejsn/gtfs-generators](https://gitlab.com/vekejsn/gtfs-generators).
- Generator README identifies [w3.srbvoz.rs](https://w3.srbvoz.rs/) as the underlying source.
- Candidate GTFS: [Srbija Voz GTFS package](https://gitlab.com/api/v4/projects/vekejsn%2Fgtfs-generators/packages/generic/srbijavoz-gtfs/latest/srbijavoz_gtfs.zip).
- A public feed is documented by [vozovi.rs](https://vozovi.rs/en/o-nama), but no explicit redistribution licence for the underlying timetable data has been confirmed.
- Status: **not mirrored** until Srbija Voz or the relevant data owner confirms reuse and redistribution rights.

## Croatia — HR (pending licence)

- Publisher: HŽ Putnički prijevoz d.o.o.
- Dataset: [HŽPP timetable in GTFS format](https://m-data.gov.hr/ckan/en/dataset/vozni-red-h-putni-kog-prijevoza-u-gtfs-obliku).
- Candidate download: [HŽPP GTFS](https://www.hzpp.hr/GTFS_files.zip).
- The official CKAN record says the archive is public and updated daily, but its licence field is **No License Provided**.
- Status: **not mirrored** until the data owner confirms reuse terms or provides an explicit licence.

## Hungary — HU (access request required)

- Publisher: MÁV-csoport.
- Dataset: [GTFS download request form](https://www.mavcsoport.hu/gtfs-igenybejelento).
- MÁV states that its regularly updated GTFS timetable database is free of charge.
- Access requires a company request with company name, address and contact details.
- Status: **not mirrored** until access is granted and the applicable terms are confirmed.

## Montenegro — ME and Bosnia and Herzegovina — BA (pending source split and permission)

- A community [Srbija Voz merged feed](https://mobilitydatabase.org/feeds/gtfs/mdb-2927) lists coverage across Serbia, Montenegro, Hungary and Bosnia and Herzegovina.
- Candidate archive: [srbijavoz_merged.zip](https://gitlab.com/api/v4/projects/vekejsn%2Fgtfs-generators/packages/generic/srbijavoz-merged-gtfs/latest/srbijavoz_merged.zip).
- The feed is not yet a verified standalone dataset for either country. Country-specific extraction and underlying operator redistribution rights must be confirmed.
- Status: **not mirrored**.

## Türkiye — TR (pending source terms)

- Candidate TCDD feed is listed in the [community GTFS generator README](https://gitlab.com/vekejsn/gtfs-generators/-/raw/main/README.md).
- Candidate archive: [TCDD GTFS](https://gitlab.com/api/v4/projects/vekejsn%2Fgtfs-generators/packages/generic/tcdd-gtfs/latest/tcdd_gtfs.zip).
- No explicit licence for the underlying TCDD timetable data has been confirmed.
- Status: **not mirrored**.

## Czechia — CZ (pending primary-source terms)

- Candidate national railway feed: [CZPTT GTFS](https://data.jr.ggu.cz/results/latest/CZPTT_GTFS.zip).
- Producer: [JrUtil](https://data.jr.ggu.cz/), which converts source timetable data to GTFS.
- Transitland metadata reports CC0-1.0, but the producer's own page does not clearly state the underlying timetable-data licence. The producer also warns that the source data may not be sufficiently accurate.
- Status: **not mirrored** until primary-source terms and quality are confirmed.


## Switzerland — CH

- Publisher: Business office SKI, on behalf of the Swiss Federal Office of Transport.
- Dataset: [Timetable 2027 (GTFS2020)](https://data.opentransportdata.swiss/en/dataset/timetable-2027-gtfs2020).
- The dataset is published twice weekly and covers 13 December 2026 through 11 December 2027.
- Terms: [opentransportdata.swiss Open Data Terms of Use](https://opentransportdata.swiss/en/terms-of-use/).
- The terms permit processing and publication of file-based open data without registration or payment, require source citation, and require raw data to be updated at the same frequency as the source.
- The pipeline retains rail services only.
- Attribution: **Source: opentransportdata.swiss – Timetable 2027 (GTFS2020).**

## Ireland — IE

- Publisher: National Transport Authority (NTA).
- Dataset: [NTA GTFS](https://data.gov.ie/dataset/nta-gtfs).
- Download: [Transport for Ireland GTFS](https://www.transportforireland.ie/transitData/Data/GTFS_All.zip).
- Licence: [Creative Commons Attribution 4.0 International (CC BY 4.0)](https://creativecommons.org/licenses/by/4.0/).
- The national feed is multimodal. The pipeline retains rail routes, trips, stops and stop times only.
- Attribution: **Source: National Transport Authority / Transport for Ireland – GTFS – CC BY 4.0.**

## Poland — PL

- Producer/source: [Polish Trains GTFS](https://gtfs.kasznia.net/), based on public railway timetable data.
- Download: [Unified Polish Trains GTFS](https://gtfs.kasznia.net/static/polish-trains.zip).
- Licence: [Creative Commons Attribution 4.0 International (CC BY 4.0)](https://creativecommons.org/licenses/by/4.0/).
- The archive is larger than 300 MB. Preserve its `attributions.txt` entries and source attribution.
- Attribution: **PKP Polskie Linie Kolejowe S.A. and the Polish Trains GTFS producer – CC BY 4.0.**

## Spain — ES

- Publisher: Renfe-Operadora.
- Dataset: [High-speed, long-distance and medium-distance timetables](https://data.renfe.com/dataset/horarios-de-alta-velocidad-larga-distancia-y-media-distancia/resource/25d6b043-9e47-4f99-bd91-edd51d782450).
- Download: [Renfe GTFS](https://ssl.renfe.com/gtransit/Fichero_AV_LD/google_transit.zip).
- Licence: [Creative Commons Attribution 4.0 International (CC BY 4.0)](https://creativecommons.org/licenses/by/4.0/).
- Scope excludes Cercanías and FEVE. The required attribution is **Powered by MITRAMS**, with a link to the Spanish Ministry of Transport.
- Attribution: **Powered by MITRAMS – Source: Renfe-Operadora. https://www.transportes.gob.es/**.

## Germany — DE (pending feed merge)

- Publisher: GTFS.DE / DELFI e.V.
- Free feeds: [Long-distance rail](https://download.gtfs.de/germany/fv_free/latest.zip) and [regional rail](https://download.gtfs.de/germany/rv_free/latest.zip).
- Licence: [Creative Commons 4.0](https://creativecommons.org/licenses/by/4.0/).
- Free feeds cover the next seven days and are published daily. A combined national rail feed requires safe merging of both datasets.
- Status: **not mirrored as a combined country feed yet**.

## Norway — NO (pending endpoint confirmation)

- Publisher: Entur.
- Dataset information: [Entur national timetable exports](https://developer.entur.no/open-data/timetable).
- The official documentation confirms daily timetable dumps and NLOD licensing. The stable national GTFS download URL still needs to be identified and tested before mirroring.
- Licence: [Norwegian Licence for Open Government Data (NLOD)](https://data.norge.no/nlod/en/2.0/).

## Denmark — DK (pending endpoint confirmation)

- Publisher: Rejsekort & Rejseplan A/S.
- Dataset: [Rejseplanen GTFS](https://datavejviser-indtastning.digst.govcloud.dk/dataset/rejseplanen-gtfs).
- Licence: [Creative Commons Attribution 4.0 International (CC BY 4.0)](https://creativecommons.org/licenses/by/4.0/).
- Scope includes trains and buses; the exact stable download endpoint must be confirmed before automation.

## Sweden — SE (pending API access)

- Publisher: Samtrafiken / Trafiklab.
- Dataset: [GTFS Sweden 3](https://www.trafiklab.se/sv/api/gtfs-datasets/gtfs-sweden/).
- Static national GTFS is updated daily, but an API key is required. Access and licence terms must be confirmed before mirroring.

## United Kingdom — GB (pending registration)

- Publisher: Rail Settlement Plan / Association of Train Operating Companies.
- Dataset: [Rail Timetables](https://data.europa.eu/data/datasets/rail-timetables).
- Licence: [Creative Commons Attribution 2.0 UK](https://creativecommons.org/licenses/by/2.0/uk/legalcode), with additional terms and annual licence acceptance.
- Free registered access is described as allowing the user's own business purposes, including end-user timetable information. Registration and terms review are required before use.

## Estonia — EE and Italy — IT

- Estonia has regional GTFS sources and a community mirror; national rail coverage and each source's licence must be checked before combining.
- Italy publishes fragmented regional/operator datasets rather than one confirmed national GTFS feed. Each region and operator must be assessed separately.


## Austria — 2027 follow-up source (pending free registration)

- Publisher: Mobilitätsverbünde Österreich OG.
- Dataset: [Fahrplandaten Eisenbahn (GTFS) – aktuell](https://data.mobilitaetsverbuende.at/de/data-sets).
- The 2027 feed includes ÖBB, Raaberbahn/GYSEV, Montafonerbahn, WESTbahn and ÖGEG; additional regional railways are supplied through the responsible transport associations.
- Licence: [MVO Terms of Use](https://mobilitaetsverbuende.atlassian.net/wiki/spaces/DBP/pages/185237505/Terms+of+Use).
- The terms permit commercial use, modifications, redistribution and public availability with attribution. The source asks application publishers to notify `services@mobilitaetsverbuende.at`.
- **Access requirement:** free manual registration at the MVO data platform and manual acceptance of the licence before scripted downloads. No credentials are stored in this repository.
- Required attribution: **Data source: Mobilitätsverbünde Österreich OG - data.mobilitaetsverbuende.at**.

## Switzerland — CH (pending reliable endpoint)

- The official 2027 GTFS dataset is documented at [opentransportdata.swiss](https://data.opentransportdata.swiss/en/dataset/timetable-2027-gtfs2020), with timetable coverage from 13 December 2026 to 11 December 2027 and a stated twice-weekly update interval.
- The [Open Data Terms of Use](https://opentransportdata.swiss/en/terms-of-use/) allow file-based reuse without payment or registration, subject to attribution and keeping data current.
- The CKAN API returned HTTP 403 from GitHub Actions, so this source is currently disabled. It will not be retried on every daily run until a reliable download endpoint is confirmed.


## Latvia — LV

- Publisher/data owner: VSIA Autotransporta direkcija / Pasažieru vilciens (Vivi).
- Dataset: [Domestic railway timetable in GTFS format](https://data.gov.lv/dati/eng/dataset/iekszemes-dzelzcela-vilcienu-kustibas-saraksts-gtfs-formata).
- Official operator page: [Vivi open data](https://www.vivi.lv/lv/sadarbiba/atvertie-dati/).
- Download: [Vivi GTFS](https://www.vivi.lv/uploads/GTFS.zip).
- Licence: [CC0 1.0](https://creativecommons.org/publicdomain/zero/1.0/).
- The current catalogued timetable covers 14 December 2025 through 12 December 2026 and is updated monthly. The feed is enabled while current; the next timetable must replace it when published.
- Attribution: **Source: Vivi / VSIA Autotransporta direkcija (CC0 1.0).**

## Moldova — MD (pending direct URL resolution)

- Publisher/data owner: Calea Ferată din Moldova (CFM), distributed by [e-orar.md](https://e-orar.md/en/network/open-data/).
- The current passenger-rail GTFS is version 1.0.11, valid 22 November 2026 through 31 December 2027, and contains five passenger train groups.
- [e-orar.md terms and project legal framework](https://e-orar.md/en/network/operator/) state that reuse of public timetables is permitted with attribution under Moldova Law No. 305/2012.
- The open-data page says the archive is directly downloadable from a stable URL, but the exact link could not be resolved. Status: **not mirrored until the direct URL is confirmed**.
- Attribution: **Source: Calea Ferată din Moldova (CFM) via e-orar.md.**

## Portugal — PT (pending licence)

- Publisher: Comboios de Portugal (CP).
- Current feed: [CP GTFS](https://publico.cp.pt/gtfs/gtfs.zip); catalogue: [Transitland CP feed](https://www.transit.land/data/feeds/f-eyc-cp).
- The feed is current and covers CP passenger rail, but the official publisher's licence is not indicated in the available source records.
- Fertagus publishes a separate CC BY 4.0 feed, but it does not represent the national network.
- Status: **do not mirror the CP feed until the publisher confirms reuse terms**.

## Lithuania — LT and Slovakia — SK (pending source confirmation)

- **Lithuania:** a current LTG Link GTFS candidate is listed by a community catalogue, but the primary publisher's redistribution licence and a stable direct source endpoint have not been confirmed.
- **Slovakia:** no current national ZSSK railway GTFS feed has been confirmed; the community catalogue currently lists several bus feeds, not a verified national rail feed.
- Neither country is mirrored until a suitable source and reuse terms are verified.
