---
id: lithium-rich-halo-stars
name: "51 old stars with far too much lithium"
short_description: "Iron-poor stars with about 2 to 50 times the usual lithium, and extra sodium too"
claim: "51 iron-poor stars (iron about 1/10 to 1/900 of the Sun's) show a lithium line at 6708 Å far stronger than normal for old stars: 50 in DESI DR1 and one in SDSS. In the 23 stars where it could be tested cleanly, 21 also have stronger sodium lines than near-identical normal stars."
claim_type: new candidates
kind: lithium-rich stars
uat: ["Lithium stars", "Population II stars", "Chemically peculiar stars", "Halo stars"]
moving: false
discoverer: "Naelis (@NaelisSegal)"
discovered_date: "2027-01-01"
viewer: figure
images:
  figure: "findings/assets/lithium-rich-halo-stars/figure.webp"
  figure_caption: "Average spectrum of the lithium-rich stars (blue) and of near-identical normal stars (green). Left: lithium. Right: the two sodium lines, using only stars moving fast enough that gas in space cannot be mistaken for the star."
coords:
  ra_deg: 211.66159
  dec_deg: 50.53615
identifiers: ["Gaia DR3 1511439815128177152", "Gaia DR3 5742001499543511808", "Gaia DR3 4446522196368493952", "Gaia DR3 1316897759627517952", "Gaia DR3 2240290508219727360", "Gaia DR3 1915581153757684864", "Gaia DR3 1381322372146432000", "Gaia DR3 3145385149943996288"]
summary_rows:
  - label: "Lithium-rich stars"
    value: "51"
    dim: "50 from DESI DR1, one from SDSS"
  - label: "Searched"
    value: "About 144,000 stars"
    dim: "120,298 in DESI, 24,044 in SDSS"
  - label: "Seen by a second telescope"
    value: "8 stars"
    dim: "LAMOST or SDSS"
  - label: "Extra sodium"
    value: "21 of 23 stars"
    dim: "Compared with 12 near-identical stars each"
reproduce:
  command: "python3 findings/code/lithium-rich-halo-stars/check.py"
  files:
    - path: findings/code/lithium-rich-halo-stars/stars.csv
      label: "All 51 stars, and four unclear ones"
    - path: findings/code/lithium-rich-halo-stars/sodium.csv
      label: "Sodium in each star and its twins"
    - path: findings/code/lithium-rich-halo-stars/check.py
      label: "Recounts the numbers in this entry"
    - path: findings/code/lithium-rich-halo-stars/measure_lithium.py
      label: "How the lithium line was measured"
    - path: findings/code/lithium-rich-halo-stars/compare_sodium.py
      label: "How twins were picked and sodium compared"
  repo: null
  data_inputs: "DESI DR1 spectra and stellar catalogue, SDSS DR17 and SDSS-V DR20 spectra, LAMOST DR12 spectra, Gaia DR4"
credit:
  observed_by: "DESI, SDSS, LAMOST and ESA Gaia"
  measured_by: "Analysis largely by Claude (Anthropic)"
  found_by: "Naelis with Claude (Anthropic). This type of star was already known: Li et al. 2018, Matsuno et al. 2025 and others"
data:
  survey: "DESI DR1, SDSS, LAMOST, Gaia DR4"
  release: "Public archive data"
  usage_rules: "Public"
known_check:
  date: "2027-01-01"
  sources: ["SIMBAD", "LAMOST medium-resolution lithium catalogue", "GALAH DR3 and DR4", "Li et al. 2018", "Shen et al. 2026", "Skydex"]
  result: "None of the 51 is listed as lithium-rich in SIMBAD, in the LAMOST medium-resolution lithium catalogue or among the 33 stars of Shen et al. 46 of them were also compared with GALAH and other published lists, with no match. Shen et al. searched DESI for lithium-rich stars with hidden partners but published no DESI list, so they may have seen some of these."
reported_to: "not yet"
---

## Plain-language summary

Nearly all old, warm stars carry about the same small amount of lithium. We found 51 with far more, most of them 5 to 50 times the usual amount. They tend to have extra sodium too, which is a clue to what happened to them.

## Introduction

Stars destroy lithium as they age, so an old star with lots of it must have got it from somewhere. [Li et al.](https://arxiv.org/abs/1801.00090) found 12 such stars in 2018. In 2025 [Matsuno et al.](https://arxiv.org/abs/2502.18552) studied four in detail. Most had normal chemistry except for lithium and sodium, and the team suggested that exploding white dwarfs, called novae, had sprayed them. We looked for more stars, and tested the sodium.

## Methods

We measured the lithium line in 120,298 warm, iron-poor DESI stars and 24,044 from SDSS. Each line had to be in the right place, with the right width, and at least 4 times its error. We ran the same test at eight places where no line should be.

For sodium, we compared 46 of the stars with 12 near-identical normal stars each, chosen without looking at sodium. Gas in space also absorbs sodium light, so the main test used only stars moving faster than 120 km/s. We ran it on a first group, then repeated it on different stars.

## Results

51 stars are in the final list. The eight empty places suggest about two of the lines we found could be flukes. We then looked at every line and set aside four doubtful stars, which are marked in the table. We also left out a weak SDSS line and an SDSS star that is probably young. The one SDSS star we kept rests on a single spectrum and is the least certain. LAMOST or SDSS shows the line in eight of the DESI stars. Three are giants and the rest have not reached that stage.

The clearest is Gaia DR3 1511439815128177152, where the line is 25 times its error.

| Group | Stars with more sodium than their twins | Typical extra line strength |
|---|---|---|
| First | 12 of 13 | 115 mÅ |
| Repeat, different stars | 9 of 10 | 124 mÅ |

With the four doubtful stars put back in, the repeat is 12 of 14 and 78 mÅ. Among the eight fastest stars of the first group, all eight have extra sodium.

## Discussion

The sodium fits the nova idea but does not prove it. In the repeat group, calcium and two empty places also came out 15 to 30 mÅ high, so part of its extra sodium is probably a measuring offset. The lithium amounts are estimates from low-resolution spectra. Sharp spectra of the brightest stars would settle both, and could look for nitrogen, which Matsuno et al. found in the one star they could test.
