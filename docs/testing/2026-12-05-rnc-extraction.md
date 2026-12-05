# Legacy RNC extraction — 2026-12-05

The owner copied `NOAA_RNC.zip` to the existing Finder share after Mac expansion
failed. Extraction on BOATPI5 succeeded, all files passed integrity checks, and
OpenCPN indexed 2,106 raster charts. An actual raster display and representative
Mac SMB reads passed. The reason Mac expansion failed remains undiagnosed.

## Source and storage

- Source in Finder: `Charts/NOAA-RNC/Archives/NOAA_RNC.zip`.
- Extracted folder: `Charts/NOAA-RNC/Charts/NOAA_RNC`.
- Application path: `/exchange/Charts/NOAA-RNC/Charts/NOAA_RNC`.
- Host exchange base: `/srv/travboat-navigation/data/exchange/opencpn-v3d`.
- ZIP size: 6,117,563,772 bytes; expanded size: 6,117,178,438 bytes.
- ZIP SHA-256: `af666098b15a036710b59d79a36dae27ea8ccd569122c14a86fe9d4c76f7602d`.

The owner supplied this legacy collection; its repository URL was not supplied.
The original ZIP is retained. The full per-file CRC, SHA-256 and size manifest is
`Charts/NOAA-RNC/Archives/NOAA_RNC-extraction-20261205.json` on the share. Neither
charts nor the full manifest are committed to Git.

## Extraction and integrity

Inspected all ZIP members before extraction: no traversal paths, symlinks,
special files, encryption, duplicate names or case-folding collisions. The
archive contains 3,146 files: 2,134 KAP, 1,007 BSB, two XML and one each SQLite,
torrent and XLSX. Ancillary files were retained as data, not executed.

Used the Pi's existing Python ZIP support. Extraction ran as desktop UID/GID
1000 with supplementary groups dropped and umask 077. A new staging directory
outside the registered chart root prevented scanning a partial collection;
existing destinations were not overwritten. Every member passed its ZIP CRC,
then every extracted file was reread and its SHA-256 compared with the hash from
extraction. Source size, modification time and inode remained stable throughout.
The verified staging directory was renamed into its final location.

All 3,146 files passed. Source hashing, extraction and disk verification took
28.36 seconds. Free space afterward was 447,452,016,640 bytes (about 447 GB).
Files are mode 0600, directories 0700, owned by UID/GID 1000. No extraction
package, container image, mount, service or network-policy change was needed.

## OpenCPN and share checks

The existing `/exchange/Charts/NOAA-RNC/Charts` registration was retained. Used
**Options → Charts → Chart Files → Scan Charts and Update Database → Apply**;
the normal scan completed without an application or container restart. A forced
database rebuild was not used.

The resulting index contains 2,106 raster KAP paths and retains all 3,413 ENC
paths present immediately before this operation. The owner had downloaded more
ENCs since the earlier consolidation checkpoints. All 12 currently configured
downloader catalogs still point to `/home/ubuntu/Charts/ENC/Shared`.

Selected the blue chart-bar entry whose tooltip identified `11460_1.kap` at
1:466,940. A scanned raster chart rendered in the Florida Atlantic coast quilt;
the final view was around 1:442,000. An available green entry returns to ENC.
This is one representative rendering check, not a review of every chart.

The Mac SMB mount sees all 3,146 extracted files. Reads of `14913_7.kap`,
`11382_1.kap` and `11406.bsb` matched the Pi manifest hashes. The source ZIP
remains in Archives.

Before/after snapshots confirm unchanged logical navigation objects and counts,
SQLite integrity, original four bench chart hashes, and desktop container
identity/start time. The container remains healthy. Graphics settings and empty
navigation input configuration were preserved; no feeds or outputs were enabled.

## Chart-data limits

The other 28 KAP files are cover, index, notes or profile pages. Inspection of
every skipped header found no `REF/`, `PLY/` or `KNP/` mapping records. They are
retained and passed extraction checks, but do not initialize as chart maps:

- `11451_17`, `12285_18`.
- `14786_79` through `14786_85`.
- `14842_45` through `14842_48`.
- `14846_39` through `14846_41`.
- `14853_48` through `14853_51`.
- `14886_15` through `14886_16`.
- `14916_37` through `14916_40`.
- `14926_33` through `14926_34`.

Four indexed charts logged invalid/unsupported datum values: `19016_1.KAP`,
`19019_1.KAP` and `19022_1.KAP` specify `ASTRONOMIC DATUMS (GENERAL)`;
`81071_1.kap` specifies `UNKNOWN`. No chart metadata was altered. These warnings
need review before relying on those charts.

Header samples show differing dates: Traverse City `14913_7.kap` has a
2016-01-01 edition and 2023-04-01 NTM date; Pensacola `11382_1.kap` has a
2012-10-01 edition and 2024-04-27 NTM date. Integrity and rendering do not
establish current accuracy or whole-library coverage. The title of
`14972_1.KAP` refers to Keweenaw Waterway including Torch Lake, not the owner's
Lower Peninsula Torch Lake. Elk/Torch Lake coverage remains unproven.

## Evidence and recovery

Ignored evidence: `local/validation/2026-12-05-rnc-extraction/`, including the
manifest, extraction log, `index-verify.txt`, all skipped-page headers, before/
after snapshots and actual display screenshots. The specific index verification
matches ENC paths under Shared and tests each actual KAP path in the index;
earlier generic binary-string parsing is not the retention result.

Protected pre-scan backup on BOATPI5:
`/srv/travboat-navigation/config/rnc-extraction-before-20261205/`, containing
the profile, chart index and a consistent SQLite navigation database backup.
This is same-disk rollback material, not an independent disaster-recovery copy.

If the added library must be removed, move the extracted `NOAA_RNC` directory
outside the registered Charts root, retain the source ZIP/manifest and run a
normal chart scan. Do not restore the old navigation database over later owner
object edits merely to remove charts. No rollback was needed in this test.

Repository checks passed: child `make check` (five exchange tests passed; five
browser bridge tests skipped by their dependency guards), parent `make check`
(four tests passed), and both `git diff --check` runs. These checks supplement
the actual Pi extraction, OpenCPN display and SMB verification above.
