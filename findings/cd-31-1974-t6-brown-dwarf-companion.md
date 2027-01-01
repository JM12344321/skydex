---
id: cd-31-1974-t6-brown-dwarf-companion
name: "The nearby binary star CD-31 1974 has a cold brown dwarf companion at 31 parsecs"
short_description: "A brown dwarf listed as a lone object moves with a pair of red dwarfs 100 light-years away, and Euclid shows its methane"
claim: "The brown dwarf candidate CWISE J044013.02-310127.5 is a wide companion of the binary red dwarf CD-31 1974 (HIP 21733, HDS 602) at 30.8 pc, 235 arcsec or 7,250 au away in projection. Its motion over 11 years, (21.9, 159.9) +- 5 mas/yr, equals the long-term motion of the binary, (16.6, 159.0) mas/yr. Its public Euclid spectrum shows the water and methane bands of a T dwarf, type about T6 (+- 2), and its brightness is normal for that type at the distance of the star. Backyard Worlds (Schneider et al. 2026) found the object and estimated T6 and 36 pc; the link to the star and the spectral type are new."
claim_type: new discovery
status: candidate
kind: ultracool-dwarf-companion-candidates
uat:
- T dwarfs
- Brown dwarfs
- Wide binary stars
- Substellar companion stars
- Proper motions
moving: false
discoverer: Avi Agola (@Phytonking)
discovered_date: '2027-01-01'
images:
  cutout: findings/assets/cd-31-1974-t6-brown-dwarf-companion/motion_and_spectrum.webp
  fov_arcsec: 60
  survey: auto
coords:
  ra_deg: 70.054322
  dec_deg: -31.023963
  epoch_mjd: 60552.0
identifiers:
- CWISE J044013.02-310127.5
- CD-31 1974
- HIP 21733
- HDS 602
- Gaia DR4 4877843702949070336
- Gaia DR4 4877843702949070464
summary_rows:
- label: Motion of the brown dwarf
  value: "(21.9, 159.9) +- 5.0 mas/yr"
  dim: "14 DECam detections 2013 to 2018, VISTA 2014, Euclid 2024; parallax of the star included"
- label: Motion of the binary star
  value: "(16.6, 159.0) mas/yr"
  dim: "Hipparcos 1991 to Gaia 2017, which averages out its orbit"
- label: Distance and separation
  value: "30.8 pc; 235 arcsec, 7,250 au projected"
  dim: "Gaia DR4 parallax 32.47 +- 0.02 mas"
- label: Spectral type
  value: "about T6, +- 2"
  dim: "Euclid spectrum against 123 dwarfs of known type"
- label: Brightness
  value: "J = 17.90, W2 = 15.59, W1 - W2 = 2.46"
  dim: "absolute J = 15.5 and W2 = 13.1 at the distance of the star, normal for about T6 to T7"
reproduce:
  files:
  - path: findings/code/cd-31-1974-t6-brown-dwarf-companion/positions.csv
    label: Every dated shift of the brown dwarf, with the shift of the star
  - path: findings/code/cd-31-1974-t6-brown-dwarf-companion/spectrum.csv
    label: The Euclid spectrum, in steps
  - path: findings/code/cd-31-1974-t6-brown-dwarf-companion/motion.py
    label: Fits the motion, with parallax
  - path: findings/code/cd-31-1974-t6-brown-dwarf-companion/typ.py
    label: Compares the spectrum with dwarfs of known type
  - path: findings/code/cd-31-1974-t6-brown-dwarf-companion/spl.py
    label: Averages the spectra in steps
  - path: findings/code/cd-31-1974-t6-brown-dwarf-companion/figure.py
    label: Draws the picture
  repo: null
  data_inputs: "Euclid DR1 catalogue and combined spectra (IRSA); single detections in the NOIRLab Source Catalog DR2; VHS DR5; CatWISE2020; Gaia DR4; Hipparcos (van Leeuwen 2007)"
credit:
  observed_by: "ESA Euclid; ESA Gaia / DPAC; ESA Hipparcos; DECam via the NOIRLab Source Catalog; VISTA (VHS); WISE"
  measured_by: "Schneider et al. 2026 (arXiv:2604.01323, Backyard Worlds: Planet 9), who found the object and estimated its type; Gaia DPAC and Hipparcos (star); motion and spectral type measured for this entry"
  found_by: "The object: the Backyard Worlds: Planet 9 project. Its link to CD-31 1974: Avi Agola (@Phytonking) with Claude Code (Anthropic), which ran the search and analysis"
data:
  survey: Euclid; Gaia; NOIRLab Source Catalog; VHS; CatWISE; Hipparcos
  release: Euclid DR1; Gaia DR4; NSC DR2; VHS DR5; CatWISE2020
  usage_rules: "Public archive data; credit ESA/Euclid/Euclid Consortium, ESA/Gaia/DPAC, NASA/IPAC IRSA, NOIRLab, ESO/VISTA, NASA WISE"
known_check:
  date: '2027-01-01'
  sources:
  - "arXiv:2604.01323: the object is in Table 1, and is not among the companions listed in the text"
  - "SIMBAD (mirror): no entry at the object; titles of the 15 papers on CD-31 1974"
  - "Washington Double Star Catalog: lists only the close pair HDS 602"
  - "By position: Kiwy et al. 2022, Rothermich et al. 2024, Best et al. 2021, UltracoolSheet, and the tables of arXiv:2611.35138, 2612.17138 and 2612.08216"
  - "Skydex, GitHub code search and web search for the names"
  - "Not checked: ADS full text"
  result: "No earlier link between the object and CD-31 1974 was found."
reported_to: not yet
viewer: data-plot
viewer_data:
  plot:
    made_from: {"file": "findings/code/cd-31-1974-t6-brown-dwarf-companion/positions.csv", "x": "star_shift_arcsec", "y": ["measured_shift_arcsec"], "err": "error_arcsec", "by": "direction"}
    mode: "scatter"
    x_label: "Shift of the star (arcsec)"
    y_label: "Shift of the brown dwarf (arcsec)"
    series:
      - label: "east"
        style: points
        points:
          [[-0.178, -0.226, 0.146], [-0.161, -0.185, 0.156], [-0.16, -0.136, 0.076], [-0.161, -0.208, 0.144], [-0.097, -0.076, 0.111], [-0.126, -0.22, 0.145], [-0.145, -0.234, 0.106], [-0.161, -0.142, 0.112],
           [-0.112, -0.14, 0.13], [-0.126, -0.155, 0.082], [-0.178, -0.186, 0.092], [-0.159, -0.178, 0.056], [-0.145, -0.146, 0.11], [-0.159, -0.132, 0.145], [-0.161, -0.168, 0.06], [0, 0.038, 0.04]]
      - label: "north"
        style: points
        points:
          [[-1.702, -1.646, 0.146], [-1.545, -1.614, 0.156], [-1.533, -1.463, 0.076], [-1.543, -1.523, 0.144], [-0.931, -0.849, 0.111], [-1.201, -1.257, 0.145], [-1.391, -1.469, 0.106], [-1.545, -1.481, 0.112],
           [-1.07, -1.032, 0.13], [-1.201, -1.282, 0.082], [-1.702, -1.734, 0.092], [-1.519, -1.537, 0.056], [-1.391, -1.41, 0.11], [-1.524, -1.532, 0.145], [-1.541, -1.536, 0.06], [0, 0.007, 0.04]]
---

## Plain-language summary
CD-31 1974 is a pair of red dwarf stars about 100 light-years from us. Volunteers and astronomers of the Backyard Worlds project recently listed a faint, very cold object nearby in the sky, as a loner. We find that it travels exactly with the pair, so the three belong together. A spectrum from the Euclid space telescope shows methane, which means that the object is a cold brown dwarf: too small to shine as a star.

## Introduction
The stars of a system share one distance and one age, so a brown dwarf beside a star is far more useful than a lone one. Here the star is itself a close pair with an orbit in the Washington catalogue, which offers a way to weigh the stars too. T dwarfs are the brown dwarfs cool enough for methane.

## Methods
We searched Euclid DR1 for cool objects that move with nearby Gaia stars. This one is 235 arcsec from CD-31 1974. We collected all of its dated positions, removed the yearly parallax shift expected at the star's distance, and fitted a motion. The two stars orbit each other, which bends their Gaia motions (33 and 2 mas/yr eastward). We therefore compared with the long-term motion of the pair, from Hipparcos in 1991 to Gaia in 2017.

## Results
![Left: shift of the brown dwarf (dots) and of the binary (lines). Right: its Euclid spectrum (white) with the best-matching dwarf (orange).](findings/assets/cd-31-1974-t6-brown-dwarf-companion/motion_and_spectrum.webp)

The brown dwarf and the binary differ by 5 mas/yr, about 1 sigma, out of a motion of 160. The object moved 1.7 arcsec in 11 years, so a fixed background source is ruled out.

Three other facts agree. The spectrum has deep water and methane bands; the five best-matching known dwarfs are of types T4 to T8.5. The colour W1 - W2 = 2.46 is that of a late T dwarf. The brightness gives the normal value for about T6 to T7 at 31 pc, and Schneider et al. had estimated 36 pc from W2 alone.

## Discussion
As a control, we repeated the search at positions shifted away from the real stars. Eight false pairs there passed the motion test for nearby stars. In three, the object has a usable spectrum, of a late M dwarf. The other five could not be typed. A chance match within a few mas/yr of this fast motion, at the right distance, is very unlikely.

No parallax or radial velocity of the brown dwarf exists, and its spectrum is too noisy for a finer type. SIMBAD lists the star as M0.5Vke, with emission lines that can mark activity and sometimes youth; its age is not known to us. An age for the star, and a better spectrum of the brown dwarf, are the next steps.
