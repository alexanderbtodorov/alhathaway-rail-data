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
- The portal's terms permit free reuse, including commercial reuse, with attribution.
- Required attribution: **Source: NMBS-SNCB – Open Data – [dataset update date]**.

## Netherlands — NL

- Publisher/source: NS timetable via NDOV-loket / openOV.
- Download: [NS latest GTFS](https://data.ndovloket.nl/ns/ns-latest.zip).
- Licence: [CC0 1.0](https://data.ndovloket.nl/LICENTIE-CC0.TXT).
- Scope: NS passenger railway services only; this is not a complete all-operator national timetable.
- Source note: **Data source: NS / NDOV-loket (CC0 1.0).**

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
- The aggregate source lists Hellenic Train and ferry operators; the website must expose rail services only.
- Attribution: **Source: Hellenic Train and associated feed contributors via Transitland; ODbL 1.0.**

## North Macedonia — MK

- Publisher/source: [North Macedonia Railways Transport (MŽT) GTFS project](https://github.com/deryclem/gtfs-north-macedonia).
- Download: [GTFS ZIP](https://raw.githubusercontent.com/deryclem/gtfs-north-macedonia/main/gtfs-north-macedonia.zip).
- Repository licence: [CC0 1.0](https://creativecommons.org/publicdomain/zero/1.0/).
- Attribution is not required by CC0; a courtesy source note is retained: **Source: North Macedonia Railways Transport (MŽT) GTFS project (CC0 1.0).**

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
