# Data sources, licences and attribution

This repository contains **rail timetable data only**. It does not contain the Al Hathaway website's HTML, CSS, JavaScript or WordPress code. International GTFS files are downloaded, validated, filtered to passenger rail services and published as versioned GitHub Release assets. Bulgaria remains on its independent integration.

A country is marked as published only after the source archive passes ZIP/GTFS validation, has a usable service period and is attached to a release. The applicable source licence is recorded in `manifest.json`; a software project's licence does not automatically license the timetable data it processes.

## Published rail datasets

### Luxembourg — LU

- Publisher: Administration des transports publics.
- Source: [Public transport schedules and stops (GTFS)](https://data.public.lu/en/datasets/horaires-et-arrets-des-transport-publics-gtfs/).
- Licence: [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).
- The multimodal source is filtered to rail services.
- Attribution: **Source: Administration des transports publics – Open Data – [source update date].**

### Belgium — BE

- Publisher: NMBS-SNCB, via the [Belgian Mobility Open Data Portal](https://data.belgianmobility.io/en/data.html).
- Source: [NMBS-SNCB GTFS static feed](https://opendata-discovery-gtfs-static.api.production.belgianmobility.io/api/gtfs/feed/nmbssncb/static).
- Licence: [CC BY 4.0](https://data.belgianmobility.io/en/terms.html).
- Attribution: **Source: NMBS-SNCB – Open Data – [source update date].**

### Netherlands — NL

- Publisher/source: OVapi / NDOV-loket.
- Download: [Current national OVapi GTFS](https://gtfs.ovapi.nl/nl/gtfs-nl.zip).
- Licence: [CC0 1.0](https://data.ndovloket.nl/LICENTIE-CC0.TXT).
- The multimodal source is filtered to passenger rail routes, trips, stops and stop times.
- Attribution: **Data source: OVapi / NDOV-loket (CC0 1.0).**

### Finland — FI

- Publisher: Fintraffic / Digitraffic.
- Download: [Passenger train GTFS](https://rata.digitraffic.fi/api/v1/trains/gtfs-passenger.zip).
- Source information: [Digitraffic railway data](https://www.digitraffic.fi/en/railway-traffic/).
- Licence: [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).
- Attribution: **Source: Fintraffic / Digitraffic – CC BY 4.0.**

### Greece — GR

- Source: Hellenic Train and associated feed contributors, distributed through the [Transitland feed mirror](https://www.transit.land/data/feeds/f-hellenic~train~gr).
- Download: [Current Hellenic Train GTFS mirror](https://jbb.ghsq.de/gtfs/gr-hellenic-train.gtfs.zip).
- Licence: [Open Database License 1.0 (ODbL 1.0)](https://opendatacommons.org/licenses/odbl/1-0/).
- The aggregate source may contain ferry services; only rail routes are exposed.
- Attribution: **Source: Hellenic Train and associated feed contributors via Transitland; ODbL 1.0.**

### North Macedonia — MK

- Source project: [North Macedonia Railways Transport (MŽT) GTFS](https://github.com/deryclem/gtfs-north-macedonia).
- Download: [GTFS ZIP](https://raw.githubusercontent.com/deryclem/gtfs-north-macedonia/main/gtfs-north-macedonia.zip).
- Repository/data licence: [CC0 1.0](https://creativecommons.org/publicdomain/zero/1.0/).
- Attribution: **Source: North Macedonia Railways Transport (MŽT) GTFS project (CC0 1.0).**

### Slovenia — SI

- Publisher/data owner: DUJPP – Družba za upravljanje javnega potniškega prometa.
- Dataset: [National timetables (GTFS)](https://nap.si/en/datasets_details?id=8db7cc40-3770-d834-5e15-81a0a7763f58).
- Download: [DUJPP national GTFS](https://dujpp.si/gtfs/dujpp-ijpp.zip).
- Licence: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/).
- The national feed includes scheduled rail and bus services; the published railway archive retains rail services only.
- Attribution: **Source: DUJPP – National Timetables (GTFS), Slovenia – CC BY-SA 4.0.**

### Austria — AT

- Publisher: ÖBB-Personenverkehr AG.
- Dataset: [ÖBB GTFS Fahrplan](https://data.oebb.at/de/datensaetze~soll-fahrplan-gtfs~).
- Current 2026 archive: [GTFS_Fahrplan_2026.zip](https://static.web.oebb.at/open-data/soll-fahrplan-gtfs/GTFS_Fahrplan_2026.zip).
- Licence: [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).
- The current published 2026 timetable covers 14 December 2025 through 12 December 2026. It includes ÖBB passenger services and selected additional operators, not every Austrian operator.
- The 2027 MVO feed is a separate source requiring free manual registration and acceptance of its terms; no credentials are stored in this repository.
- Attribution: **Source: ÖBB-Personenverkehr AG – GTFS Fahrplan – CC BY 4.0.**

## Sources not mirrored pending rights, access or technical confirmation
- **Estonia (EE):** Transpordiamet's official open data is free to reuse with attribution and may not be older than 7 days in public applications. However, the official [Public Transport Register Open Data page](https://transpordiamet.static.live.vportal.ee/uhistranspordi-infosusteem) points to peatus.ee/gtfs, whose documented GTFS ZIP route currently redirects to an application-closed page. No community mirror is used until its freshness and redistribution terms can be independently verified.

- **Serbia (RS):** the community [GTFS generator](https://gitlab.com/vekejsn/gtfs-generators) exposes a candidate feed for Srbija Voz, but no explicit redistribution licence for the underlying timetable data has been confirmed. The generator's software licence does not license the source timetable. [Official Srbija Voz planner](https://w3.srbvoz.rs/).
- **Türkiye (TR):** the community TCDD GTFS generator does not grant redistribution rights for the underlying TCDD timetable data. The feed is not mirrored until the data owner confirms reuse. [Official TCDD planner](https://www.tcddtasimacilik.gov.tr/).
- **France (FR):** SNCF timetable data is available under ODbL 1.0 plus specific National Access Point conditions. Those conditions include republication obligations for certain derived databases. It is not mirrored until a compliant publication path is confirmed. [Dataset](https://transport.data.gouv.fr/datasets/horaires-sncf) · [ODbL conditions](https://doc.transport.data.gouv.fr/le-point-d-acces-national/cadre-juridique/conditions-dutilisation-des-donnees/licence-odbl).
- **Czechia (CZ):** [CZPTT GTFS](https://data.jr.ggu.cz/results/latest/CZPTT_GTFS.zip) combines timetable data with station-location sources carrying different terms, including ODbL and CC BY-SA. The combined redistribution obligations and quality have not yet been resolved.
- **Hungary (HU):** MÁV's GTFS database is free of charge, but access requires a company request and acceptance of the applicable terms. [Request form](https://www.mavcsoport.hu/gtfs-igenybejelento).
- **Sweden (SE):** Trafiklab's national GTFS is updated regularly, but an API key is required and the access/licence conditions must be confirmed. [GTFS Sweden](https://www.trafiklab.se/sv/api/gtfs-datasets/gtfs-sweden/).
- **United Kingdom (GB):** Rail timetable data requires free registration and annual licence acceptance, with additional terms. Registration and terms review are pending. [Rail timetables](https://data.europa.eu/data/datasets/rail-timetables).
- **Montenegro (ME) and Bosnia and Herzegovina (BA):** the available community archive combines several countries and operators. Country-specific extraction and underlying operator redistribution rights are not yet confirmed.
- **Portugal — CP national network:** CP publishes a current GTFS feed, but the official publisher's licence is not indicated in the available source records. Only the separately licensed Fertagus commuter-rail corridor is being prepared for partial publication. [CP GTFS](https://publico.cp.pt/gtfs/gtfs.zip).
- **Slovakia (SK):** the official data.gov.sk catalogue lists CC0 1.0, while a secondary catalogue reports CC BY 1.0; attribution would be retained. However, the candidate [ŽSR GTFS URL](https://www.zsr.sk/files/pre-cestujucich/cestovny-poriadok/gtfs/gtfs.zip) returned a 221,763-byte response that is not a ZIP/GTFS archive. The feed is disabled until a valid current archive and service period are confirmed.
- **Italy (IT):** available rail data is fragmented by operator or region; source coverage and licence terms must be assessed separately before combining.

## Bulgaria — BG

Bulgaria is intentionally excluded from this repository. The website continues to use its separate BGNAP/BDZ integration and independent cache.

## Attribution, integrity and retention

- Keep each country's source, licence, service scope and attribution attached to that country's dataset.
- Do not assume one country's licence applies to another country's data.
- Do not infer a data licence from the software licence of a converter or scraper.
- Do not mark a dataset as published until its source archive has been downloaded and validated.
- Record retrieval timestamp, source update date, service period, SHA-256 checksum, route counts and release asset name in `manifest.json`.
- Preserve source-provided `attributions.txt` entries when present.
- Retain the current and previous release for each country to support rollback.
- This repository stores timetable data only; the Al Hathaway website code remains in WordPress.
