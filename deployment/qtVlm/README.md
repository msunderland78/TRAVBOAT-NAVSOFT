# qtVlm deployment assets

## Artifact inspection — 2026-12-04 local / December 5 UTC

The vendor's [current Raspberry category](https://www.meltemus.com/index.php/en/applications/category/9-raspberrypi)
lists `qtVlm-6.0.1-rpi5_64.tar.gz`, dated 2026-10-27, for Bookworm/Pi 5.
The [older category](https://www.meltemus.com/index.php/en/applications/category/20-raspberry-pi)
still lists 5.12.28 dated September 15. Use the category linked from the current
downloads overview when evaluating candidates; the older page does not establish
the current version. The About-dialog version remains to be verified after launch.

The archive was downloaded for inspection over verified HTTPS from the vendor's
[download summary](https://www.meltemus.com/index.php/en/applications/summary/9-raspberrypi/1048-qtvlm-6-0-0-4).
It is 80,852,302 bytes with locally computed SHA-256
`a86e2f90546702a67412be5f494380dcd83c01e8a7992040759c1b0ce05769c0`.
The digest identifies the downloaded artifact; no independent vendor signature
or published checksum was found in the inspected pages.

Archive contents and the launcher were read without execution. The main binary
has an ELF64 little-endian AArch64 header and ARM64 dynamic-loader path.
Its SHA-256 is
`a553897998f5ed90e457a6a1531c1ee50f603f04ffb6df3bee9a64d1b163de2b`.
The supplied launcher changes to `/home/pi/qtVlm/` and invokes `./qtVlm -platform
xcb`; those are vendor defaults, not selected BOATPI5 paths. A future launcher
must use the actual installation directory.

The [product page](https://www.meltemus.com/index.php/en/meltemus-licences)
describes desktop/Raspberry use as free. The download summary's license field
is `None`; that does not grant redistribution rights. The archive filename
inventory contains no LICENSE, COPYING, EULA, NOTICE or README candidate, and
the launcher instructions provide no application license. Applicable packaging
and redistribution terms remain unresolved. Do not embed or distribute the
binary in an image until those terms are established; a private vendor-directory
mount remains a candidate subject to the applicable terms.

The archive, extracted inspection files and metadata remain on the Mac in ignored
`local/validation/2026-12-05-qtVlm/`. Nothing was copied to the Pi, installed or
executed. Ubuntu/Bookworm dependency compatibility, writable state paths,
GSHHS/assets, offline startup and rendering remain untested. After OpenCPN and
the workbook prerequisites, resolve those items and use the prepared NOAA chart
fixtures for an independent qtVlm test. Both applications remain in scope.
