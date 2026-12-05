<p align="center">
  <img src="blckswan-kunst/app/src/main/assets/brand/blckswan-wordmark.svg" alt="BLCKSWAN" width="380">
</p>

<h1 align="center">K U N S T</h1>
<p align="center"><strong>Et museum for kunsten som ikke ba om å bli funnet.</strong></p>
<p align="center">DIGITAL ARKEOLOGI · ASCII · POESI · SATIRE · GIT SOM MEDIUM</p>
<p align="center">
  <a href="https://github.com/bspippi1337/kunst/actions/runs/47565481075"><strong>Android 6.1.0 – APK og SHA-256</strong></a> ·
  <a href="https://github.com/bspippi1337/kunst/actions/workflows/build.yml">Byggestatus</a>
</p>

---

Git er ikke bare et sted å lagre kode. Det er en vegg, en notatbok, en tidsmaskin og et arkiv over spor som ellers ville forsvunnet. Et dikt kan ligge i en commit-melding. Et terminalmaleri kan gjemme seg i en punktfil. En vits kan være selve navnet på en branch.

**BLCKSWAN KUNST** samler disse sporene i en selvstendig, native Android-utstilling. Her er GitHub kilden, ikke utstillingslokalet.

> **6.1.1 · Pixel Grid:** Ny geometrisk ASCII/Unicode-renderer. Se [nyeste APK-bygg](https://github.com/bspippi1337/kunst/actions/workflows/build.yml). Lenken til 6.1.0 nedenfor er forrige verifiserte APK.

## ART IN THE TRACES | The hidden art of Git

[Watch the English documentary at the museum](https://bspippi1337.github.io/kunst/#documentary) · 1:58 · English narration and captions.

The finished film is archived under `documentary/` together with English subtitles and SHA-256. The Pages player uses the local MP4, not a temporary HeyGen stream.

## Nettutstilling

**[Åpne BLCKSWAN KUNST på GitHub Pages](https://bspippi1337.github.io/kunst/)** · [Publiseringsstatus](https://github.com/bspippi1337/kunst/actions/workflows/pages.yml)

Responsiv nettutstilling med samme originalmateriale som Android-appen, kategorier, søk i fulltekst, bildegalleri, zoom og markerbar originaltekst. Alle kunstfiler pakkes på nettstedet ved bygging. Første publisering krever at Pages er aktivert med GitHub Actions som kilde.

## Et museum, ikke en lenkesamling

| Utstilling 6.1 | Antall |
| --- | ---: |
| Tekstverk med lokal originaltekst | 20 |
| Originale bildeoppføringer | 43 |
| Utstillingsoppføringer totalt | **63** |
| Katalogposter som avventer originalmateriale | 30 |

- Originaltekst kan leses og markeres i appen. ASCII og Unicode vises med monospace, i SVG- og PNG-utstillingskopier.
- Originalbilder bygges inn i APK-en. Monoblokken vises i dokumentert rekkefølge: 30 hovedruter og 12 alternative ruter.
- Søk, utstillingskategorier og navigasjon fungerer lokalt.
- Kildelenker fører til originalfilen eller Git-historikken, men er aldri nødvendige for å se verket.
- En tittel, beskrivelse, URL eller generisk illustrasjon alene er **ikke** et utstillingsverk.

## Fra samlingen

Originale tegnkomposisjoner tegnes i et fast pikselrutenett, uten fontfallback, mellomrom mellom blokker eller kunstig linjeavstand. PNG-visningene nedenfor er lokale, og kildeformatet er bevart i arkivet.

<p align="center"><img src="docs/previews/git-log-graffiti.png" alt="Git Log Graffiti, original tegnkomposisjon" width="744"></p>
<p align="center"><em>Git Log Graffiti · ungtb10d</em></p>

<p align="center"><img src="docs/previews/hest.png" alt="Hest, ASCII-kunst fra en skjult fil" width="504"></p>
<p align="center"><em>Hest · skjult i .hest</em></p>

<p align="center"><img src="docs/previews/todo-fuck-commit.png" alt="TODO: FUCK, Unicode-graffiti" width="336"></p>
<p align="center"><em>TODO: FUCK · commit-kunst</em></p>

<p align="center"><img src="docs/previews/ormen-tunge.png" alt="Ormen Tunge, kort dikt fra commit-historikken" width="232"></p>
<p align="center"><em>Ormen Tunge · et dikt bevart i Git</em></p>

## Arkeologien fortsetter

Utgangspunktet er kontoene `bspippi1337`, `ungtb10d`, `holdfastfasthold`, `blcksec`, `blckswan1337`, `jegerpippi`, `pippianders` og `anderspippi`. Flere aliaser kan legges til etter bekreftelse.

Kartleggingsverktøyet undersøker offentlig repo-inventar, følgernettverk, alle tilgjengelige branches og tags, commit-meldinger, historiske filnavn og metadata. Funn vurderes før publisering. Følgerrelasjoner alene beviser ikke eierskap.

```sh
python3 tools/art_archaeology.py --deep
```

Bruk `--owner USER` for nye bekreftede aliaser og `--include-forks` ved behov. Et GitHub-token i `GH_TOKEN` er valgfritt. Rapporter, speil og kandidater lagres lokalt. Kartleggingen er ikke komplett; de 30 ventende postene ligger [utenfor appen](blckswan-kunst/archive/pending-originals.json), inntil originalmaterialet er lokalisert.

## Bygg og installer

Den native appen ligger i [blckswan-kunst/](blckswan-kunst/). GitHub Actions bygger en debug-signert release-APK og publiserer SHA-256 sammen med den.

**[Last ned byggartefakten for 6.1.0](https://github.com/bspippi1337/kunst/actions/runs/47565481075/artifacts/15952056822)** (ZIP med APK og SHA-256; GitHub kan kreve innlogging).

For lokal bygging: JDK 17, Gradle 8.13, Android SDK 36, Python 3, Pillow og DejaVu Sans Mono.

```sh
python3 -m pip install Pillow
cd blckswan-kunst
gradle assembleRelease
```

Originalbilder hentes fra fastlåste Git-revisjoner under bygging, kontrolleres mot blob-hash og pakkes som PNG. Selve appen krever ikke GitHub eller nettverk for utstillingsvisning. Byggingen er verifisert i Actions; fysisk Android-testing er ikke dokumentert her.

---

<p align="center"><strong>GIT IS THE CANVAS. COMMITS ARE THE BRUSHSTROKES.</strong><br>BLCKSWAN KUNST · FWD FTW.</p>
