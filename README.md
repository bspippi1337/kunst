# BLCKSWAN KUNST · Digital arkeologi

Native Android gallery: [blckswan-kunst](blckswan-kunst/). Version 6.0 adds SVG artwork plates, build-time offline PNGs, hidden commit art, and the complete Monoblokken sequence.

## Find the rest of the archive

```sh
# Optional: export GH_TOKEN from an authenticated GitHub CLI session.
python3 tools/art_archaeology.py --deep
```

The scanner enumerates public repositories and following/follower relationships for eight confirmed aliases, mirrors all reachable refs, and produces local candidates for commit art, hidden files, historical paths and metadata. Add confirmed aliases with `--owner USER`. Forks are skipped for deep scans unless `--include-forks` is set. Network neighbours are suggestions, never treated as verified aliases. Reports and mirrors are local only; review candidates before publication. Coverage and failures are recorded. Private repositories, deleted/unreachable history, and unattributed art require separate review.

[APK build and artifacts](https://github.com/bspippi1337/kunst/actions/workflows/build.yml)
