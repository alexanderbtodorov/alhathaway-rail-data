# Al Hathaway Rail Data

A public, data-only repository for international railway timetable datasets used by the Al Hathaway timetable website.

## What belongs here

- Versioned static GTFS timetable archives, distributed as GitHub Release assets.
- Dataset metadata and the machine-readable `manifest.json`.
- Source, licence and attribution notices.

## What must never be stored here

- Website, WordPress, plugin, theme or application source code.
- API keys, passwords, tokens or other credentials.
- Personal or client data.
- Unlicensed or paid-for datasets.

The repository and all selected data sources must remain free to use. No paid services or automatic billing are part of this design.

## Country separation and priority

Each country is a separate dataset and a separate country selection in the website. Benelux is not a combined dataset.

Initial mirroring priority is now the Balkans and Bulgaria's neighbours: Serbia, Romania, Greece, North Macedonia, Türkiye, Montenegro, Bosnia and Herzegovina, Croatia, Slovenia, Hungary and Austria. The repository's `country_order` and `priority_tiers` are the machine-readable priority register.

Currently enabled additional candidates include Slovenia (official DUJPP GTFS, CC BY-SA 4.0) and Austria (ÖBB GTFS, CC BY 4.0). Both multimodal feeds are reduced to rail-only before publication. Serbia, Croatia, Hungary, Montenegro, Bosnia and Herzegovina and Türkiye are registered but remain disabled until source access and redistribution terms are confirmed.

The Czech national rail GTFS is registered as a candidate; its producer's own terms need confirmation before mirroring.

France (`FR`) is queued pending review of the ODbL-specific conditions. Romania, Croatia and Türkiye remain pending until redistribution rights for the underlying timetable data are confirmed.

Further countries will be added when a suitable free source can be downloaded and validated.

## Bulgaria is deliberately separate

Bulgaria (`BG`) is excluded from this repository and from its release process.

The Bulgarian timetable must continue to use its own BGNAP source, its own intermediary/proxy, its own cache and its own last-verified archive. It must keep working if GitHub is unavailable. No Bulgarian timetable dependency may be introduced here.

## Distribution model

- The default branch contains metadata and automation only; large timetable ZIP files do not belong in Git history.
- Verified international datasets are published as immutable, per-country GitHub Release assets.
- Asset names follow `gtfs-{COUNTRY_CODE}-{YYYYMMDD}.zip`.
- The root `manifest.json` is the index consumed by the website. A country is available only when its status is `published` and it has a verified release asset.
- Keep the latest two verified releases per country available for rollback.
- The website validates the manifest and downloaded archive, and tries the previous verified release if the current asset is unavailable or fails its SHA-256 check.
- Only small metadata may be cached in WordPress. GTFS ZIP binaries must never be stored in WordPress transients or the database.

## Publication checks

A source feed is not marked as published until all applicable checks pass:

1. Download succeeds and the ZIP archive opens.
2. ZIP CRC integrity checks pass.
3. Required GTFS files are present and readable.
4. Core timetable tables contain records.
5. At least one railway route is present.
6. Source URL, retrieval time, source update date, licence and attribution are recorded.
7. SHA-256 checksum is calculated and stored in the manifest.

See [ATTRIBUTION.md](ATTRIBUTION.md) for verified source references and reuse notices. Countries with pending licences, source access or country partitioning remain disabled and are not exposed as available feeds. Ireland, Poland and Spain are now published. Switzerland is queued pending a reliable download endpoint (the CKAN API returned HTTP 403 from GitHub Actions). Austria's 2027 MVO source requires free manual registration and licence acceptance. Latvia is now an enabled candidate under CC0 1.0. Moldova's CFM feed is reusable with attribution but its direct URL still needs resolution. Portugal's CP feed has no declared licence, Lithuania's source terms need confirmation, and Slovakia has no confirmed national rail GTFS. Norway, Denmark, Sweden, Germany and the United Kingdom remain queued behind their access/merge requirements. See `scripts/refresh_gtfs.py` and `.github/workflows/refresh-gtfs.yml` for the automated publishing process.
