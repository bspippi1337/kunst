# BLCKSWAN KUNST 6.0 · Digital arkeologi

Native Android museum. 75 displayable works in 93 catalog records; source-only records remain in the archive, not in the exhibition. Original text plates are committed as SVG. The build generates PNG plates and fetches the 42 pinned Monoblokken JPG originals, validates their Git blob hashes and embeds PNG copies. No network required in the app.

## Build
Install Python 3, Pillow, DejaVu Sans Mono and Android SDK 36; run `gradle assembleRelease` in this directory. Build requires network for original comic images and dependencies. Source-only records remain pending retrieval. Existing v4 text plates retain previous catalog provenance, not independently verified originals.

## Provenance
Source URLs for newly imported works point to immutable commits or blobs. Comic order follows the original README (30 panels + 12 alternatives). No automatic publication of arbitrary metadata or private data.
