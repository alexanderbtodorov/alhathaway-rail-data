# Al Hathaway Rail Data

A public, **data-only** repository for international railway timetable datasets used by the Al Hathaway World Railway Navigator.

## Repository contents

- Versioned static GTFS timetable archives published as per-country GitHub Release assets.
- The machine-readable `manifest.json`, including source URLs, licences, attribution, service periods and SHA-256 checksums.
- Source and reuse notices in [ATTRIBUTION.md](ATTRIBUTION.md).
- The automated GTFS validation, filtering and publishing workflow.

## What must never be stored here

- Website, WordPress, plugin, theme or application source code.
- API keys, passwords, tokens or other credentials.
- Personal or client data.
- Paid-for or unlicensed timetable datasets.

The repository and selected sources must remain free to use. No paid services or automatic billing are part of this design.

## Current published coverage

The following country feeds have verified GitHub Release assets:

**LU, BE, NL, FI, GR, MK, SI, AT, CZ, CH, IE, PL, ES, DE, NO, DK, LV, MD, PT, US, CA, NZ and AU.**

- **Germany (DE):** national long-distance and regional rail GTFS feeds are merged; the published dataset currently contains 1,159 validated rail routes. Bus, tram and metro services are excluded.
- **Canada (CA):** VIA Rail intercity services plus exo commuter trains in Greater Montréal. The merged feed contains 23 passenger rail routes, 345 trips and 491 stops. VIA Rail uses the Open Government Licence – Canada 2.0; exo uses CC BY 4.0. GO Transit and other commuter networks are not included.
- **New Zealand (NZ):** Auckland Transport regional GTFS under CC BY 4.0. The validated archive currently contains 1 rail route, 12 trips and 15 stops, valid through 21 March 2027. This is partial Auckland coverage only, not a national New Zealand timetable; Great Journeys and other regional rail operators are not included.
- **Australia (AU):** four official sources provide partial coverage of Victoria, South East Queensland, metropolitan Adelaide and Perth. The validated merged archive contains 113 passenger rail routes, 39,185 trips and 1,010 stops, valid through 9 April 2027. Three sources use CC BY 4.0; Transperth uses the Public Transport Authority of Western Australia's redistribution licence and requires a free-source notice. It is not a national Australian timetable.
- **Switzerland (CH):** official SBB/SKI national GTFS under the opentransportdata.swiss file-based open-data terms; the validated 2027 timetable contains 721 passenger rail routes, 89,698 trips and 8,414 stops, valid from 13 December 2026 through 11 December 2027. Bus, tram, metro, boat and cableway services are excluded.
- **Norway (NO):** official Entur national GTFS, filtered to passenger rail services under NLOD 2.0.
- **Denmark (DK):** official Rejseplanen GTFS under CC BY 4.0; the validated archive contains 39 passenger rail routes, 23,682 trips and 546 stops, valid through 24 February 2027. Bus, metro, tram and ferry services are excluded.
- **Moldova (MD):** CFM passenger-rail GTFS, reusable with attribution; the current timetable covers 22 November 2026 through 31 December 2027.
- **Bulgaria (BG):** deliberately not part of this repository; it remains on its independent BGNAP/BDZ integration.

See [ATTRIBUTION.md](ATTRIBUTION.md) for the exact publisher, licence and required attribution for every country.

## Countries being prepared

- **Estonia (EE):** the official Public Transport Register data is freely reusable with attribution and a 7-day maximum data age, but the documented peatus.ee GTFS download currently redirects to an application-closed page. The source remains disabled until an official direct ZIP endpoint is restored; no unverified community mirror is used.
- **Malaysia (MY):** official KTMB national GTFS is available free under CC BY 4.0 and is documented to update daily. Automated ZIP/GTFS validation is in progress; only passenger trains are included, not urban LRT/MRT or buses.
- **Taiwan (TW):** the official TDX API requires a registered access token. The public Transitland mirror returned HTTP 401, so automated mirroring is disabled until authorised access is available.
- **Austria (AT):** the broader MVO 2027 rail GTFS is available and includes ÖBB, WESTbahn, GYSEV/Raaberbahn, Montafonerbahn and ÖGEG. A free MVO account and manual acceptance of the data licence are required before download; current observed dataset version: `20261128-0133_gtfs_evu_2027_cleaned.zip` (version 29792). [MVO data portal](https://data.mobilitaetsverbuende.at/de/data-sets).
- **Hungary (HU):** MÁV has published its 2026/27 domestic railway timetable, valid 13 December 2026–11 December 2027. The public PDF is not GTFS; the free GTFS dataset still requires a company request and approval of access terms. [Official timetable](https://www.mavcsoport.hu/printpdf/210973) · [GTFS request](https://www.mavcsoport.hu/gtfs-igenybejelento).

- **Croatia (HR):** rechecked 3 December. HŽPP's timetable page (last changed 25 November) still says the 2025/26 timetable ends 12 December 2026. The latest captured official GTFS version has 143 routes and service through 13 December 2026; no 2026/27 replacement is visible yet. The national open-data catalogue lists public access and daily updates but leaves the dataset licence blank, so verify the default CC BY terms before publication. [HŽPP timetable](https://www.hzpp.hr/en/timetable) · [official GTFS record](https://www.transit.land/data/feeds/f-hzpp) · [open-data catalogue](https://m-data.gov.hr/ckan/en/dataset/vozni-red-h-putni-kog-prijevoza-u-gtfs-obliku).
- **Romania (RO):** rechecked 3 December. The combined seven-operator GTFS remains the 2025/26 edition, valid through 12 December 2026; no 2026/27 replacement has been published. CFR Călători confirms the new timetable starts 13 December 2026, but its ticket-sale notice does not establish that the combined open GTFS is ready. Publication remains blocked until a replacement feed is downloaded and has at least 30 days of validity. [Unified GTFS archive and validity note](https://mariuscomper.uk/gtfs-feroviar/en/index.html) · [CFR 2026/27 announcement](https://www.cfrcalatori.ro/en/comunicate/temporary-decrease-of-the-period-of-anticipation-for-buying-tickets/).

**New Zealand (NZ)** is published for Auckland regional rail only; do not treat it as national coverage. **Italy (IT)** is being prepared using the licensed Trenord regional GTFS for Lombardia only; it is not national coverage and will publish only after a refreshed timetable has at least 30 days of validity. **Czechia (CZ):** the official PID GTFS for Prague and its region is published under CC BY; the validated rail-only archive contains 97 passenger rail routes, 9,109 trips and 1,044 stops. The feed updates daily; this is regional, not national coverage. **Slovakia (SK)** remains pending: the candidate ŽSR URL returned a non-ZIP response, so no invalid timetable was published. **Serbia (RS), Montenegro (ME) and Bosnia and Herzegovina (BA):** community timetable feeds exist, but the underlying railway operators' redistribution rights are not confirmed. Serbia's vozovi.rs identifies a daily merged Srbija Voz/ŽPCG GTFS generator, while its terms do not grant rights to redistribute the raw timetable data. Montenegro's identified ŽPCG-only feed has 8 routes and service through 12 December 2026, but no explicit data licence was found. No standalone nationally complete, clearly licensed Bosnia and Herzegovina feed has been confirmed. These countries remain disabled until permission and current service validity are established. [vozovi.rs data sources](https://vozovi.rs/en/o-nama) · [vozovi.rs terms](https://vozovi.rs/en/uslovi-koriscenja) · [ŽPCG timetable](https://www.zpcg.me/en/timetable).

Other countries remain pending where redistribution rights, access, source quality, country separation or technical coverage are not yet sufficiently confirmed. A generator's software licence is never treated as a licence for the timetable data it processes.

## Country separation and priority

Each country has its own dataset, release assets and website selection. Benelux is not a combined country dataset. The machine-readable `country_order` and `priority_tiers` in `manifest.json` define the order for new sources, with Bulgaria's neighbours and the Balkans prioritised before the rest of Europe and other continents.

## Bulgaria is deliberately separate

Bulgaria (`BG`) is excluded from this repository and its release process.

The Bulgarian timetable continues to use its own BGNAP source, intermediary/proxy, cache and last-verified archive. It must keep working if GitHub is unavailable. No Bulgarian timetable dependency may be introduced here.

## Distribution and rollback

- The default branch contains metadata and automation only; large timetable ZIP files do not belong in Git history.
- Verified international datasets are published as immutable, per-country GitHub Release assets.
- Asset names follow `gtfs-{COUNTRY_CODE}-{YYYYMMDD}.zip`.
- The website consumes the root `manifest.json`. A country is available only when its status is `published` and it has a verified release asset.
- Keep the current and previous verified release for each country to support rollback.
- The publishing workflow protects both manifest-referenced releases and prunes older releases by their actual creation date.
- Only small metadata may be cached in WordPress. GTFS ZIP binaries must never be stored in WordPress transients or the database.

## Publication checks

A source feed is not marked as published until all applicable checks pass:

1. Download succeeds and the ZIP archive opens.
2. ZIP CRC integrity checks pass.
3. Required GTFS files are present and readable.
4. Core timetable tables contain records.
5. At least one railway route is present.
6. The service period has not expired; sources may set a minimum remaining validity window.
7. Source URL, retrieval time, source update date, licence and attribution are recorded.
8. SHA-256 checksum is calculated and stored in the manifest.

The workflow runs daily. Per-source `check_interval_days` avoids redundant downloads while still forcing a refresh when the current feed expires or its release asset is missing. See [ATTRIBUTION.md](ATTRIBUTION.md) for verified source references and reuse notices.
