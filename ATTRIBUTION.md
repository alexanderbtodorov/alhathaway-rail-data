# Data sources, licences and attribution

This repository redistributes timetable data only after the source and applicable reuse terms have been checked. The licence of each dataset remains the licence stated by its original publisher.

## Luxembourg — LU

- Publisher: Administration des transports publics.
- Dataset: [Public transport schedules and stops (GTFS)](https://data.public.lu/en/datasets/horaires-et-arrets-des-transport-publics-gtfs/).
- Licence: [Creative Commons Attribution 4.0 International (CC BY 4.0)](https://creativecommons.org/licenses/by/4.0/).
- Source update verified: 26 November 2026.
- Suggested attribution: **Source: Administration des transports publics – Open Data – [dataset update date]**.
- Note: the source is multimodal. Only rail services are to be exposed in the railway timetable.

## Belgium — BE

- Publisher: NMBS-SNCB, via the [Belgian Mobility Open Data Portal](https://data.belgianmobility.io/en/data.html).
- Operator information: [SNCB developer data FAQ](https://www.belgiantrain.be/en/support/faq/faq-developers/faq-developers-data).
- Dataset: NMBS-SNCB national train timetable in GTFS static ZIP format; the portal states that static GTFS data is updated daily.
- Licence: [Creative Commons Attribution 4.0 International (CC BY 4.0)](https://data.belgianmobility.io/en/terms.html).
- Required attribution format: **Source: NMBS-SNCB – Open Data – [dataset update date]**.
- Note: confirm the exact download endpoint and archive before marking the dataset as published.

## Netherlands — NL

- Publisher/source: OVapi / NDOV-loket (openOV).
- Current GTFS: [gtfs-nl.zip](https://gtfs.ovapi.nl/nl/gtfs-nl.zip).
- Archive index: [daily archive](https://gtfs.ovapi.nl/nl/archive/).
- Source licence notice: [CC0 1.0](https://data.ndovloket.nl/LICENTIE-CC0.TXT).
- Source update verified: 1 December 2026.
- The national feed is multimodal. Only rail services are to be exposed in the railway timetable.
- Suggested source note: **Data source: NDOV-loket / openOV (CC0 1.0).**

## Attribution and integrity rules

- Keep each country's source, licence and attribution attached to that country's dataset.
- Do not assume one country's licence applies to another country's data.
- Do not mark a dataset as published until its source archive has been downloaded and validated.
- Record the retrieval timestamp, source update date, service period, SHA-256 checksum and release asset name in `manifest.json`.
- Preserve source attribution when redistributing CC BY datasets.
