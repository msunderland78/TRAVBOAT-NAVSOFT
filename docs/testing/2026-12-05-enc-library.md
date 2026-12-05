# Shared ENC download library

This records the initial six-catalog consolidation. The subsequent
[default-folder correction and Region 4 merge](2026-12-05-enc-defaults.md)
supersede the manual new-catalog destination advice below.

## Result and scope

The owner requested one download folder to avoid duplicate chart files from
overlapping catalogs. All six configured ENC catalogs now use
`/home/ubuntu/Charts/ENC/Shared`: Lake Michigan, Michigan, Virginia, Maryland,
USACE inland and Great Lakes. This remains inside persistent HOME on local NVMe,
owned by desktop UID/GID 1000; directories are private mode 0700. It is outside
the Finder exchange share. No container mount, image, service or network change
was needed. The separate prepared RNC library is unchanged and still awaits its
archive. Marine inputs/replay/outputs remain disabled; qtVlm remains on hold.

## Migration

Inspection found five catalog directories under `~/Charts/ENC` and the Great
Lakes catalog incorrectly downloading into `~/.opencpn`. All complete repeated
cell directories were byte-identical, including numeric updates and companions;
there were no edition/update conflicts to resolve. The union is 1,429 cells:
1,320 NOAA and 109 USACE. Compared with all source copies including the four
original read-only bench cells, 833 redundant active copies were consolidated.
Different chart IDs were retained even when their geographic footprints overlap.

Closed OpenCPN normally and verified its process had exited before changing its
configuration. Saved settings, object database, chart index and downloader data
in protected host `config/enc-library-before-20261205/`. Staged a complete library,
preserving file timestamps, and verified every cell's relative paths and SHA-256
hashes against its source before selecting it. The resulting library occupies
813,016,926 bytes before subsequent application metadata writes.

All six catalog XML files were retained. Merged actual per-cell downloader status
timestamps, excluding unrelated application/cache entries from the former
`.opencpn/chartdldr_pi.dat`. Repeated identical cells retain the latest recorded
download status. The chosen top-level exchange-set support files accompany the
shared library; every original variant remains in the rollback folders. No chart
edition or update chain was assembled from conflicting versions.

Moved old catalog folders into `originals/` beneath the protected rollback root.
Only positively identified downloaded chart directories, catalog XML and downloader
support files were moved out of `.opencpn`; its database, preferences, caches,
plugins and other application state remain there. Original four read-only bench
charts were neither changed nor removed, but their separate chart registration
was removed because identical complete cells are in Shared.

Updated all six downloader destinations and reduced Chart Files to:

- `/home/ubuntu/Charts/ENC/Shared`
- `/exchange/Charts/NOAA-RNC/Charts`

After startup, the old index initially pointed at moved files. The normal
**Scan Charts and Update Database → Apply** operation replaced those paths and
completed without an application exit. The earlier full-rebuild crash was not
repeated or diagnosed by this successful normal scan.

## Verification

Actual Chart Downloader screens recognized the shared library using the retained
catalogs. No bulk download or new catalog fetch was necessary for this check.

| Catalog | Charts listed | Updated | New |
| --- | ---: | ---: | ---: |
| Lake Michigan / Region 13 | 295 | 0 | 0 |
| Michigan | 499 | 0 | 0 |
| Virginia | 258 | 0 | 0 |
| Maryland | 142 | 0 | 0 |
| USACE inland | 109 | 0 | 0 |
| Great Lakes / Coast Guard District 09 | 955 | 0 | 0 |

Counts overlap; they are not additional physical copies. Existing New/Updated
preselection is retained. A manually selected current chart can still be
redownloaded into the same destination. New catalog creation still proposes a
catalog-specific path: explicitly select Shared when adding another catalog.

All 1,429 complete cell manifests match, with one active `.000` per cell ID and
correct ownership. The chart index has 1,398 unique base paths, all under Shared,
with no old download, original bench or SENC-source paths. All 1,087 previously
indexed IDs remain, and 311 additional IDs are now indexed from the Great Lakes
downloads moved out of the unregistered settings folder.

Thirty-one stored NOAA base files report initialization failure and are not in
the index. They were also absent from the old index and their bytes are unchanged;
this migration did not introduce loss of previously indexed charts. Their cause
is unresolved. Files are retained and IDs/logs recorded privately for follow-up;
do not claim that every stored chart has been rendered or validated.

The Traverse City quilt displays dense soundings and detailed harbor geometry.
Navigation database quick check passes; all object rows and original read-only
chart hashes match before migration. Graphics preferences and disabled inputs
are unchanged. Both container identities/start times remain unchanged and health
passes; only the OpenCPN application was closed/reopened.

A subsequent normal close/reopen retained the two chart directories, all six
shared downloader paths, index and detailed harbor display without another scan
or recovery prompt. Object rows/original chart hashes still matched. Repository
`make check` and whitespace checks passed; five exchange tests passed and five
existing browser tests skipped because their optional dependency is unavailable
on this Mac. No new browser protocol or full-library rendering test was performed.

Private manifests, before/after snapshots, index comparison and all six catalog
screens are under `local/validation/2026-12-05-enc-library/`. The one-time migration
and verification scripts are retained in ignored `local/tools/enc-library-*.sh`;
the migration deliberately refuses to overwrite an existing destination/backup.

## Rollback

Close OpenCPN normally before restoring configuration. Preserve any files or
catalog updates downloaded since consolidation. The host backup root contains
the prechange `opencpn.conf`, `chartlist.dat`, `navobj.db`, `chartdldr_pi.dat`,
`migration-manifest.json` and original directories. The migration did not change
navigation objects; restoring the old object database is unnecessary and could
discard later owner work.

To reverse the folder migration, restore original catalog directories to their
recorded paths and restore the compatible prechange settings/index while the app
is stopped. Retain Shared until restored files and behavior are verified. Never
register `.opencpn` as a chart source; the old Great Lakes destination itself was
incorrect, so correct that destination before further downloads even in rollback.
The four original bench charts remain available as a separate retained fallback.
This same-disk rollback is not an independent full-library backup or restore test.
