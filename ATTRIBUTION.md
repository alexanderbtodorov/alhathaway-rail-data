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

### Ireland — IE

- Publisher: National Transport Authority (NTA).
- Dataset: [NTA GTFS](https://data.gov.ie/dataset/nta-gtfs).
- Download: [Transport for Ireland GTFS](https://www.transportforireland.ie/transitData/Data/GTFS_All.zip).
- Licence: [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).
- The national multimodal feed is filtered to rail routes, trips, stops and stop times.
- Attribution: **Source: National Transport Authority / Transport for Ireland – GTFS – CC BY 4.0.**

### Poland — PL

- Producer/source: [Polish Trains GTFS](https://gtfs.kasznia.net/), based on public railway timetable data.
- Download: [Unified Polish Trains GTFS](https://gtfs.kasznia.net/static/polish-trains.zip).
- Licence: [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).
- Preserve the source `attributions.txt` entries when redistributing.
- Attribution: **PKP Polskie Linie Kolejowe S.A. and the Polish Trains GTFS producer – CC BY 4.0.**

### Spain — ES

- Publisher: Renfe-Operadora.
- Dataset: [High-speed, long-distance and medium-distance timetables](https://data.renfe.com/dataset/horarios-de-alta-velocidad-larga-distancia-y-media-distancia/resource/25d6b043-9e47-4f99-bd91-edd51d782450).
- Download: [Renfe GTFS](https://ssl.renfe.com/gtransit/Fichero_AV_LD/google_transit.zip).
- Licence: [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).
- Scope excludes Cercanías and FEVE. Required attribution: **Powered by MITRAMS**, with a link to the [Spanish Ministry of Transport](https://www.transportes.gob.es/).
- Attribution: **Powered by MITRAMS – Source: Renfe-Operadora.**

### Portugal — PT (Fertagus only; partial coverage)

- Publisher: Fertagus.
- Official record: [Portugal National Access Point — Fertagus GTFS](https://nap-portugal.imt-ip.pt/nap/multimodalsupplydetail/185).
- Official download: [Fertagus GTFS ZIP](https://www.fertagus.pt/GTFSTMLzip/Fertagus_GTFS.zip).
- Licence: [Creative Commons Attribution 4.0 International](https://creativecommons.org/licenses/by/4.0/). The Fertagus GTFS licence is recorded as CC BY 4.0 in the operator's NAP reuse record.
- The validated 2 December 2026 archive contains **3 passenger rail routes, 260 trips and 14 stops**, with service from **14 September 2026 through 14 March 2027**.
- **Coverage limitation:** Fertagus commuter trains on the Lisbon–Setúbal corridor only. Comboios de Portugal (CP) national services are not included because CP's GTFS reuse licence is not stated in the available official source record.
- Attribution: **Source: Fertagus – Fertagus GTFS timetable and stops – CC BY 4.0, listed in Portugal's National Access Point. Modified by filtering to passenger rail services only. Fertagus does not endorse this derived service.**

### Norway — NO

- Publisher: Entur.
- Dataset information: [Entur national timetable exports](https://developer.entur.no/open-data/timetable).
- Download: [Official national aggregated GTFS](https://storage.googleapis.com/marduk-production/outbound/gtfs/rb_norway-aggregated-gtfs.zip).
- Licence: [Norwegian Licence for Open Government Data (NLOD) 2.0](https://data.norge.no/nlod/en/2.0/).
- The national multimodal source is filtered to passenger rail route types. Entur recommends no more than one download per 24 hours; the pipeline observes that interval.
- Attribution: **Data made available by Entur. Contains data under the Norwegian Licence for Open Government data (NLOD) distributed by Entur.**

### Switzerland — CH

- Publisher: Business office SKI, on behalf of the Swiss Federal Office of Transport (FOT).
- Dataset: [Official opentransportdata.swiss GTFS timetable](https://opendata.swiss/en/dataset/timetable-2027-gtfs2020).
- Download: the pipeline resolves the latest official resource through the [Swiss CKAN catalogue](https://ckan.opendata.swiss/api/3/action/package_show?id=timetable-2027-gtfs2020), selecting the current or upcoming timetable according to its effective date.
- Reuse terms: [opentransportdata.swiss General Terms and Conditions of Use](https://opentransportdata.swiss/en/terms-of-use/). File-based open data can be downloaded and used without registration or payment, processed and republished. The source URL must be cited, and raw data must be updated at the same frequency as the underlying source.
- The validated 2027 archive contains **721 passenger rail routes**. The timetable period is **13 December 2026 through 11 December 2027**. The GTFS is filtered to passenger rail; buses, trams, metro, boats and cableways are excluded.
- Attribution: **Source: opentransportdata.swiss – Business office SKI, on behalf of the Swiss Federal Office of Transport (FOT). Adapted by Al Hathaway by filtering the national GTFS to passenger rail services.**

### Denmark — DK

- Publisher: Rejsekort & Rejseplan A/S.
- Dataset and download: [Rejseplanen GTFS Schedule/Static](https://labs.rejseplan.dk/hc/en-us/articles/21639730766877-Om-GTFS-Schedule-Static) · [Current GTFS ZIP](https://www.rejseplanen.info/labs/GTFS.zip).
- Licence: [Creative Commons Attribution 4.0 International](https://creativecommons.org/licenses/by/4.0/). Rejseplanen Labs confirms static GTFS may be used commercially, including on websites, subject to attribution and respectful presentation.
- The validated 2 December 2026 archive contains **39 passenger rail routes, 23,682 trips, 546 stops and 346,196 stop-time records**, with service from 30 November 2026 through 24 February 2027. Bus, metro, tram and ferry routes are excluded.
- Attribution: **Source: Rejsekort & Rejseplan A/S – Rejseplanen GTFS – CC BY 4.0. Modified by filtering the national multimodal feed to passenger railway services.**

### Latvia — LV

- Publisher/data owner: VSIA Autotransporta direkcija / Pasažieru vilciens (Vivi).
- Dataset: [Domestic railway timetable in GTFS format](https://data.gov.lv/dati/eng/dataset/iekszemes-dzelzcela-vilcienu-kustibas-saraksts-gtfs-formata).
- Official operator page: [Vivi open data](https://www.vivi.lv/lv/sadarbiba/atvertie-dati/).
- Download: [Vivi GTFS](https://www.vivi.lv/uploads/GTFS.zip).
- Licence: [CC0 1.0](https://creativecommons.org/publicdomain/zero/1.0/).
- The current catalogued timetable covers 14 December 2025 through 12 December 2026 and is updated monthly. A new timetable must replace it when published.
- Attribution: **Source: Vivi / VSIA Autotransporta direkcija (CC0 1.0).**

### Moldova — MD

- Publisher/data owner: Calea Ferată din Moldova (CFM), distributed by [e-orar.md](https://e-orar.md/en/network/open-data/).
- Download: [CFM GTFS](https://e-orar.md/gtfs/cfm_gtfs.zip).
- The current passenger-rail GTFS is version 1.0.11, valid 22 November 2026 through 31 December 2027. It contains five passenger train groups.
- Reuse terms: [e-orar.md operator and legal terms](https://e-orar.md/en/network/operator/) state that reuse of the public timetable is permitted with attribution under Moldova Law No. 305/2012. No standard CC licence is asserted.
- Attribution: **Source: Calea Ferată din Moldova (CFM) via e-orar.md; reuse permitted with attribution.**

### Germany — DE

- Publisher: GTFS.DE / DELFI e.V.
- Sources: [Long-distance rail GTFS](https://download.gtfs.de/germany/fv_free/latest.zip) and [regional rail GTFS](https://download.gtfs.de/germany/rv_free/latest.zip).
- Licence: [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).
- The two rail feeds are merged with source-specific IDs namespaced and identical station records deduplicated. The merged feed is then filtered to passenger rail route types; buses, trams and metro are excluded.
- The published archive contains 1,159 validated rail routes at the current retrieval date. The source feeds are updated daily and cover a rolling service window.
- Attribution: **Timetable data: DELFI e.V., distributed via GTFS.DE; CC BY 4.0. Source ZIP attributions, including OpenStreetMap contributors, are retained.**

### Canada — CA

- Publishers: VIA Rail Canada Inc.; exo (Greater Montréal public transit authority).
- Official datasets and downloads:
  - [VIA Rail developer resources](https://www.viarail.ca/en/developer-resources) · [VIA Rail GTFS ZIP](https://www.viarail.ca/sites/all/files/gtfs/viarail.zip)
  - [exo open data](https://client.exo.quebec/fr/a-propos/donnees-ouvertes) · [exo commuter-train GTFS ZIP](https://exo.quebec/uploads/ressources-telechargeables/a-propos/donnees-ouvertes/trains/google_transit.zip)
- Licences:
  - VIA Rail: [Open Government Licence – Canada (version 2.0)](https://open.canada.ca/en/open-government-licence-canada).
  - exo: [Creative Commons Attribution 4.0 International](https://creativecommons.org/licenses/by/4.0/). exo's official open-data page identifies the GTFS data as CC-BY.
- The validated merged feed contains **23 passenger rail routes, 345 trips and 491 stops**. It covers VIA Rail intercity services and exo commuter trains in Greater Montréal. GO Transit, UP Express and other Canadian commuter networks are not included; this is partial Canadian coverage, not a complete national rail timetable.
- Attribution: **Contains information licensed under the Open Government Licence – Canada (version 2.0). Source: VIA Rail Canada. Source: exo – Greater Montréal commuter train GTFS – CC BY 4.0. Modified by filtering the source feeds to passenger railway services only. Neither provider endorses this derived service.**

### United States — US (Amtrak-operated intercity rail only)

- Publisher: Amtrak (National Railroad Passenger Corporation).
- Official feed: [Amtrak GTFS Schedule ZIP](https://content.amtrak.com/content/gtfs/GTFS.zip) · [Amtrak official tickets](https://www.amtrak.com/tickets).
- Reuse basis: Amtrak's written response to FOIA request 26-FOI-00215, dated 7 January 2026, states that Amtrak currently has no restrictions on GTFS use and does not require a licence for commercial use where the user intends to benefit Amtrak and drive Amtrak consumer engagement. The response was publicly linked by the requester in the [OpenStreetMap community discussion](https://community.openstreetmap.org/t/gtfs-data-for-amtrak-us/98342/7) · [response PDF](https://github.com/user-attachments/files/24483097/Response.-.26-FOI-00215.pdf).
- The Al Hathaway World Railway Navigator links directly to Amtrak's official ticketing page to support the stated consumer-engagement condition. This is a conditional reuse basis, not a standard CC or open-data licence; do not imply Amtrak endorsement.
- The upstream feed includes multiple agencies and bus routes. The Al Hathaway pipeline retains only route_type 2 services belonging to the agency named `Amtrak`; all partner agencies and bus routes are excluded. **Coverage limitation:** Amtrak-operated intercity rail across the United States and cross-border routes into Canada; not a complete feed for all US commuter, regional and intercity operators.
- Attribution: **Source: Amtrak GTFS Schedule Feed. Reuse based on Amtrak's written FOIA response 26-FOI-00215 (7 January 2026), subject to the condition that the use benefits Amtrak and drives consumer engagement. The Al Hathaway World Railway Navigator links directly to Amtrak's official ticketing page. Amtrak does not endorse this derived service.**

### New Zealand — NZ

- Publisher: Auckland Transport.
- Dataset and download: [Auckland Transport GTFS data](https://at.govt.nz/about-us/at-data/gtfs-data/) · [Current GTFS ZIP](https://gtfs.at.govt.nz/gtfs.zip).
- Licence: [Creative Commons Attribution 4.0 International](https://creativecommons.org/licenses/by/4.0/).
- The validated 2 December 2026 archive contains 1 passenger rail route, 12 trips, 15 stops and 72 stop-time records, with service from 25 November 2026 through 21 March 2027. The source also contains buses and ferries, which are excluded.
- **Coverage limitation:** this is Auckland regional rail only. It is not a national New Zealand timetable and does not include Great Journeys intercity services or other regional networks.
- Attribution: **Source: Auckland Transport GTFS – CC BY 4.0. Modified by filtering to passenger rail services. Auckland Transport does not endorse this derived service.**

### Australia — AU (Victoria, South East Queensland, Adelaide and Perth only)

- Publishers: Department of Transport and Planning, Victoria (Transport Victoria); Department of Transport and Main Roads / Translink, Queensland; Department for Infrastructure and Transport / Adelaide Metro, South Australia; Public Transport Authority, Western Australia (Transperth).
- Official datasets and downloads:
  - [Transport Victoria GTFS Schedule](https://opendata.transport.vic.gov.au/dataset/gtfs-schedule) · [GTFS ZIP bundle](https://opendata.transport.vic.gov.au/dataset/3f4e292e-7f8a-4ffe-831f-1953be0fe448/resource/8af7737c-5c9e-4022-aa98-911aa04370a7/download/gtfs.zip)
  - [Translink open data](https://translink.com.au/about-translink/open-data) · [South East Queensland GTFS ZIP](https://gtfsrt.api.translink.com.au/gtfs/SEQ_SCH_GTFS.zip)
  - [Adelaide Metro developer information](https://www.adelaidemetro.com.au/developer-info) · [Current GTFS ZIP](https://gtfs.adelaidemetro.com.au/v1/static/latest/google_transit.zip)
  - [Transperth spatial data and licence agreement](https://www.transperth.wa.gov.au/About/Spatial-Data-Access) · [Current GTFS ZIP](https://www.transperth.wa.gov.au/LinkClick.aspx?link=%2FTimetablePDFs%2FGoogleTransit%2FProduction%2Fgoogle_transit.zip&mid=1470&portalid=0&tabid=267)
- Licences:
  - Victoria, Queensland and Adelaide: [Creative Commons Attribution 4.0 International](https://creativecommons.org/licenses/by/4.0/).
  - Transperth: the Public Transport Authority's [Spatial Data Access licence agreement](https://www.transperth.wa.gov.au/About/Spatial-Data-Access) grants non-exclusive, limited and revocable rights to use, reproduce and redistribute the downloadable data. When supplying or incorporating the data into another product, users must state that the data is available free of charge from www.transperth.wa.gov.au. PTA trademarks and copyrighted materials must not be used in association with the data.
- The Victoria outer ZIP contains separate operational folders: 1 (Regional Train), 2 (Metropolitan Train), 3 (Metropolitan Tram), and bus/coach modes. The Al Hathaway pipeline extracts only `1/google_transit.zip` and `2/google_transit.zip`, then merges those two rail feeds with the Translink SEQ GTFS, Adelaide Metro GTFS and Transperth GTFS. All five assembled rail inputs are filtered to passenger railway services; bus, tram, light rail and ferry services are excluded.
- The validated 2 December 2026 release contains **113 passenger rail routes, 39,185 trips and 1,010 stops**, with service through **9 April 2027**.
- The pipeline checks the combined source weekly; the publishers' own update cadences vary, and Transperth does not state a fixed refresh interval. **Coverage limitation:** this is partial Australian coverage for Victoria, South East Queensland, metropolitan Adelaide and Perth only. Other states and territories are not included.
- Attribution: **Sources: Department of Transport and Planning, Victoria; Translink, Queensland; Adelaide Metro, South Australia (CC BY 4.0); Public Transport Authority, Western Australia (Transperth spatial-data licence). Modified by extracting and merging passenger rail subfeeds only. For Transperth data, state that it is available free of charge from www.transperth.wa.gov.au. Source agencies do not endorse this derived service.**


## Approved sources awaiting automated publication

### Malaysia — MY (KTMB national rail; short rolling window)

- Publisher: Keretapi Tanah Melayu Berhad (KTMB), via Malaysia's Public Sector Open Data / data.gov.my.
- Dataset and download: [Official GTFS Static API documentation](https://developer.data.gov.my/realtime-api/gtfs-static) · [KTMB GTFS ZIP endpoint](https://api.data.gov.my/gtfs-static/ktmb).
- Licence: [Creative Commons Attribution 4.0 International](https://creativecommons.org/licenses/by/4.0/).
- The government API documentation identifies KTMB as the national railway operator and specifies a daily update at 00:01 Malaysia time. The current feed provides a short rolling service window of about 15 days; the pipeline is configured for daily checks and will publish only when at least 10 service days remain.
- Only KTMB passenger trains are included. Prasarana LRT/MRT/monorail and bus services are excluded.
- Planned attribution: **Source: Keretapi Tanah Melayu Berhad (KTMB), via Malaysia Public Sector Open Data (data.gov.my) – GTFS Static – CC BY 4.0. Modified by filtering the national feed to passenger railway services only.**


## Approved sources awaiting a sufficiently long current timetable


### Croatia — HR

- Publisher: HŽ Putnički prijevoz d.o.o.
- Dataset: [HŽPP timetable in GTFS format](https://m-data.gov.hr/ckan/en/dataset/vozni-red-h-putni-kog-prijevoza-u-gtfs-obliku).
- Download: [HŽPP GTFS](https://www.hzpp.hr/GTFS_files.zip).
- The Croatian Open Data Portal states that catalogued datasets default to a Creative Commons Attribution licence unless another licence is specified; reuse is permitted commercially and non-commercially with attribution. [Portal FAQ](https://www.data.gov.hr/en/cesto-postavljana-pitanja).
- The currently discoverable 2025/26 archive has fewer than 30 days of service remaining. The pipeline checks daily and will publish only when a replacement timetable has at least 30 days of validity.
- Planned attribution: **Source: HŽ Putnički prijevoz d.o.o., via the Croatian Open Data Portal; CC BY.**

### Romania — RO

- Source: S.C. Informatică Feroviară S.A. via [data.gov.ro](https://data.gov.ro/organization/sc-informatica-feroviara-sa); GTFS conversion by [Jonah Brüchert's exporter](https://github.com/jbruechert/data.gov.ro-gtfs-exporter).
- Candidate combined GTFS: [Romanian railway GTFS](https://jbb.ghsq.de/gtfs/ro-railway.gtfs.zip).
- Six operator datasets are published under [OGL-ROU-1.0](https://data.gov.ro/base/images/logoinst/OGL-ROU-1.0.pdf); Ferotrafic TFI is under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). The converter code is separately MIT-licensed; that software licence does not replace the data licences.
- The currently available 2025/26 feed ends 12 December 2026. CFR Călători has announced that its 2026/27 timetable takes effect on 13 December 2026 and runs through 11 December 2027; the replacement combined seven-operator GTFS is not yet available. The pipeline checks daily and will publish only when the new combined feed has at least 30 days of validity. [Official CFR Călători announcement](https://www.cfrcalatori.ro/comunicate/noul-mers-al-trenurilor-2026-2027/).
- Planned attribution: **Source: S.C. Informatică Feroviară S.A. via data.gov.ro (OGL-ROU-1.0) for six operators; Ferotrafic TFI (CC BY 4.0). GTFS conversion by Jonah Brüchert.**

### Italy — IT (Lombardia only; Trenord regional rail)

- Publisher/data owner: Trenord S.r.l.; published through Regione Lombardia's Open Data portal.
- Dataset: [Orario Ferroviario Regionale – Trips](https://www.dati.lombardia.it/d/asyc-aywm), covering Trenord and Malpensa Express.
- GTFS download: [Current GTFS ZIP](https://www.dati.lombardia.it/download/3z4k-mxz9/application/zip).
- Licence: [Creative Commons Attribution 4.0 International](https://creativecommons.org/licenses/by/4.0/). The feed is identified as CC BY 4.0 in the Transitland feed record; Regione Lombardia's open-data policy also adopts CC BY 4.0 unless a dataset specifies otherwise.
- The current independently validated feed version covers 26 July 2026 through 12 December 2026. The pipeline checks daily and will publish only after a refreshed feed has at least 30 days of service validity.
- **Coverage limitation:** Lombardia regional rail only, including Trenord and Malpensa Express. This is not a national Italian timetable. Bus services are excluded by the rail-only filter.
- Planned attribution: **Source: Trenord S.r.l. / Regione Lombardia – Orario Ferroviario Regionale (Trenord and Malpensa Express), CC BY 4.0. Modified by filtering the source GTFS to passenger rail services only.**

### Czechia — CZ (PID regional rail; partial coverage)

- Publisher: Pražská integrovaná doprava (PID) / Regional Organiser of Prague Integrated Transport.
- Dataset and official download: [PID Open Data](https://pid.cz/en/opendata/) · [PID GTFS ZIP](https://data.pid.cz/PID_GTFS.zip).
- Licence: [Creative Commons Attribution 4.0 International](https://creativecommons.org/licenses/by/4.0/). PID states that datasets downloaded directly from its website are CC BY; datasets linked from other sources may have different licences.
- The PID GTFS is updated daily and contains all PID lines in Prague and its region, including trains, with a 14-day timetable horizon. The pipeline filters the feed to passenger railway services only and requires at least 7 days of remaining validity before publication.
- **Coverage limitation:** PID regional rail services in Prague and its region only. This is not a national Czech railway timetable. PID describes the feed as a preview and warns that some information subject to stricter licences may be omitted.
- Planned attribution: **Source: Pražská integrovaná doprava (PID) – PID GTFS timetable, CC BY 4.0. Modified by filtering the source GTFS to passenger rail services only.**

### Czechia — CZ (PID regional rail; partial coverage)

- Publisher: Pražská integrovaná doprava (PID) / Regional Organiser of Prague Integrated Transport.
- Dataset and official download: [PID Open Data](https://pid.cz/en/opendata/) · [PID GTFS ZIP](https://data.pid.cz/PID_GTFS.zip).
- Licence: [Creative Commons Attribution (CC BY)](https://creativecommons.org/licenses/by/4.0/). PID states that datasets downloaded directly from its website may be redistributed with attribution and disclosure of modifications.
- The validated 3 December 2026 archive contains **97 passenger rail routes, 9,109 trips, 1,044 stops and 151,361 stop-time records**. The source is generated daily and the current feed reports service through **11 December 2027**.
- **Coverage limitation:** PID regional rail services in Prague and its region only. This is not a national Czech railway timetable. The source feed is a 14-day preview and may omit information subject to stricter licences; only passenger railway services are retained.
- Attribution: **Source: Pražská integrovaná doprava (PID) – PID GTFS timetable, CC BY. Modified by filtering the source GTFS to passenger rail services only.**

## Sources not mirrored pending rights, access or technical confirmation
- **Estonia (EE):** Transpordiamet's official open data is free to reuse with attribution and may not be older than 7 days in public applications. However, the official [Public Transport Register Open Data page](https://transpordiamet.static.live.vportal.ee/uhistranspordi-infosusteem) points to peatus.ee/gtfs, whose documented GTFS ZIP route currently redirects to an application-closed page. No community mirror is used until its freshness and redistribution terms can be independently verified.

- **Serbia (RS):** the community [GTFS generator](https://gitlab.com/vekejsn/gtfs-generators) exposes a candidate feed for Srbija Voz, but no explicit redistribution licence for the underlying timetable data has been confirmed. The generator's software licence does not license the source timetable. [Official Srbija Voz planner](https://w3.srbvoz.rs/).
- **Türkiye (TR):** the community TCDD GTFS generator does not grant redistribution rights for the underlying TCDD timetable data. The feed is not mirrored until the data owner confirms reuse. [Official TCDD planner](https://www.tcddtasimacilik.gov.tr/).
- **France (FR):** SNCF timetable data is available under ODbL 1.0 plus specific National Access Point conditions. Those conditions include republication obligations for certain derived databases. It is not mirrored until a compliant publication path is confirmed. [Dataset](https://transport.data.gouv.fr/datasets/horaires-sncf) · [ODbL conditions](https://doc.transport.data.gouv.fr/le-point-d-acces-national/cadre-juridique/conditions-dutilisation-des-donnees/licence-odbl).
- **Hungary (HU):** MÁV's GTFS database is free of charge, but access requires a company request and acceptance of the applicable terms. [Request form](https://www.mavcsoport.hu/gtfs-igenybejelento).
- **Sweden (SE):** Trafiklab's national GTFS is updated regularly, but an API key is required and the access/licence conditions must be confirmed. [GTFS Sweden](https://www.trafiklab.se/sv/api/gtfs-datasets/gtfs-sweden/).
- **United Kingdom (GB):** Rail timetable data requires free registration and annual licence acceptance, with additional terms. Registration and terms review are pending. [Rail timetables](https://data.europa.eu/data/datasets/rail-timetables).
- **Montenegro (ME) and Bosnia and Herzegovina (BA):** the available community archive combines several countries and operators. Country-specific extraction and underlying operator redistribution rights are not yet confirmed.
- **Portugal — CP national network:** CP publishes a current GTFS feed, but the official publisher's licence is not indicated in the available source records. Only the separately licensed Fertagus commuter-rail corridor is being prepared for partial publication. [CP GTFS](https://publico.cp.pt/gtfs/gtfs.zip).
- **Slovakia (SK):** the official data.gov.sk catalogue lists CC0 1.0, while a secondary catalogue reports CC BY 1.0; attribution would be retained. However, the candidate [ŽSR GTFS URL](https://www.zsr.sk/files/pre-cestujucich/cestovny-poriadok/gtfs/gtfs.zip) returned a 221,763-byte response that is not a ZIP/GTFS archive. The feed is disabled until a valid current archive and service period are confirmed.
- **Italy (IT):** a licensed regional source has been identified for Trenord and Malpensa Express in Lombardia only. The current feed ends 12 December 2026; the daily pipeline will publish a refreshed feed only after at least 30 days of service validity. This is not national Italian coverage.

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
