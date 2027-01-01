---
parent: hd-197906-inner-pair
id: three-stars-confirmed-and-weighed
title: "HD 197906: three stars confirmed without model spectra, and weighed"
kind: follow-up
author: Avi Agola (@Phytonking), with Claude (Anthropic)
date: 2027-01-01
summary: "We separate the light of the three stars without any model star. A blind search finds the 6.105-day orbit, and three spectra on it beat two free ones. The stars have about 1.26, 1.28 and 1.16 times the mass of the Sun."
reproduce:
  command: cd findings/followups/hd-197906-inner-pair/code/three-stars-confirmed-and-weighed && bash fetch.sh && bash run.sh
  files:
    - path: findings/followups/hd-197906-inner-pair/code/three-stars-confirmed-and-weighed/chart.csv
      label: The numbers in the chart
    - path: findings/followups/hd-197906-inner-pair/code/three-stars-confirmed-and-weighed/fetch.sh
      label: "Fetches the data"
    - path: findings/followups/hd-197906-inner-pair/code/three-stars-confirmed-and-weighed/tap.py
      label: "Asks the Gaia archive"
    - path: findings/followups/hd-197906-inner-pair/code/three-stars-confirmed-and-weighed/run.sh
      label: "Runs every test"
    - path: findings/followups/hd-197906-inner-pair/code/three-stars-confirmed-and-weighed/sep.py
      label: "Separates the spectra"
    - path: findings/followups/hd-197906-inner-pair/code/three-stars-confirmed-and-weighed/sep.txt
      label: "Its output"
    - path: findings/followups/hd-197906-inner-pair/code/three-stars-confirmed-and-weighed/fit.py
      label: "Orbit fit and free speeds"
    - path: findings/followups/hd-197906-inner-pair/code/three-stars-confirmed-and-weighed/fit.txt
      label: "Its output"
    - path: findings/followups/hd-197906-inner-pair/code/three-stars-confirmed-and-weighed/two.py
      label: "Two stars or three, left-out visits, clocks"
    - path: findings/followups/hd-197906-inner-pair/code/three-stars-confirmed-and-weighed/two.txt
      label: "Its output"
    - path: findings/followups/hd-197906-inner-pair/code/three-stars-confirmed-and-weighed/mass.py
      label: "Masses, light shares, brightness"
    - path: findings/followups/hd-197906-inner-pair/code/three-stars-confirmed-and-weighed/mass.txt
      label: "Its output"
    - path: findings/followups/hd-197906-inner-pair/code/three-stars-confirmed-and-weighed/plant.py
      label: "Made-up spectra"
    - path: findings/followups/hd-197906-inner-pair/code/three-stars-confirmed-and-weighed/plant.txt
      label: "Its output"
    - path: findings/followups/hd-197906-inner-pair/code/three-stars-confirmed-and-weighed/scan.py
      label: "Blind search"
    - path: findings/followups/hd-197906-inner-pair/code/three-stars-confirmed-and-weighed/scan_early.txt
      label: "Early spectra"
    - path: findings/followups/hd-197906-inner-pair/code/three-stars-confirmed-and-weighed/scan_late.txt
      label: "Late spectra"
    - path: findings/followups/hd-197906-inner-pair/code/three-stars-confirmed-and-weighed/last.py
      label: "Shuffled dates, left-out spectra, dates to observe"
    - path: findings/followups/hd-197906-inner-pair/code/three-stars-confirmed-and-weighed/last_shuffle.txt
      label: "Shuffled dates"
    - path: findings/followups/hd-197906-inner-pair/code/three-stars-confirmed-and-weighed/last_rest.txt
      label: "Left-out spectra and dates"
    - path: findings/followups/hd-197906-inner-pair/code/three-stars-confirmed-and-weighed/plot.py
      label: "Plot points"
    - path: findings/followups/hd-197906-inner-pair/code/three-stars-confirmed-and-weighed/p_early.csv
      label: "Plot: early spectra"
    - path: findings/followups/hd-197906-inner-pair/code/three-stars-confirmed-and-weighed/p_late.csv
      label: "Plot: late spectra"
  data_inputs: "Gaia DR4 epoch RVS spectra, epoch velocities and sky orbit of 6454667205379624704 (ESA)"
evidence:
  - label: "Short orbit, found blind"
    value: "6.105 days, in the early and in the late spectra"
  - label: "Three spectra on the orbit against two free ones"
    value: "better by 1,497 with 378 more free numbers"
  - label: "Visits left out"
    value: "three stars better in 21 of 26"
  - label: "Masses of A, B and C"
    value: "1.26 (0.90-1.66), 1.28 (1.07-1.49), 1.16 (1.01-1.33) Suns"
  - label: "Tilt of the two orbits"
    value: "58 (54-63) and 58.3 degrees"
viewer_data:
  plot:
    made_from: {"file": "findings/followups/hd-197906-inner-pair/code/three-stars-confirmed-and-weighed/chart.csv", "x": "x", "line": ["s1", "s2"]}
    mode: "scatter"
    x_label: "Period of the short orbit (days)"
    y_label: "Better than the median period (squares)"
    series:
      - label: "Early spectra"
        style: line
        points:
          [[2.004, 0], [2.017, 394], [2.031, 206], [2.036, 197], [2.05, 373], [2.061, 72], [2.07, 239], [2.083, 382],
           [2.095, 625], [2.114, 309], [2.116, 224], [2.135, 145], [2.143, 254], [2.16, 125], [2.17, 371], [2.187, 393],
           [2.193, 123], [2.206, 575], [2.215, 146], [2.235, 249], [2.242, 353], [2.258, 279], [2.267, 216], [2.286, 265],
           [2.292, 196], [2.303, 129], [2.325, 266], [2.336, 421], [2.348, 35], [2.36, 20], [2.373, 63], [2.38, 240],
           [2.398, 285], [2.411, 137], [2.426, 198], [2.434, 385], [2.447, 179], [2.473, 75], [2.488, 236], [2.489, 188],
           [2.503, 153], [2.525, 248], [2.539, 52], [2.546, 143], [2.571, 149], [2.586, 426], [2.599, 210], [2.612, 117],
           [2.62, 254], [2.637, 440], [2.647, 217], [2.667, 148], [2.683, 258], [2.697, 559], [2.716, 293], [2.724, 422],
           [2.746, 324], [2.764, 283], [2.78, 360], [2.784, 231], [2.809, 354], [2.817, 374], [2.834, 125], [2.847, 190],
           [2.873, 191], [2.893, 698], [2.902, 195], [2.925, 57], [2.932, 297], [2.951, 225], [2.97, 478], [2.98, 153],
           [3.003, 50], [3.027, 110], [3.032, 755], [3.052, 902], [3.065, 200], [3.094, 225], [3.097, 90], [3.12, 191],
           [3.143, 67], [3.165, 175], [3.168, 329], [3.183, 297], [3.212, 71], [3.233, 544], [3.242, 331], [3.257, 186],
           [3.279, 359], [3.309, 208], [3.321, 333], [3.341, 310], [3.363, 289], [3.376, 427], [3.385, 95], [3.418, 257],
           [3.439, 195], [3.462, 386], [3.474, 352], [3.482, 144], [3.508, 95], [3.539, 484], [3.542, 466], [3.574, 501],
           [3.581, 119], [3.602, 194], [3.639, 171], [3.661, 242], [3.67, 335], [3.683, 596], [3.72, 17], [3.739, 117],
           [3.764, 307], [3.782, 591], [3.79, 537], [3.812, 315], [3.849, 129], [3.851, 84], [3.884, 140], [3.899, 424],
           [3.916, 329], [3.95, 499], [3.981, 34], [3.987, 217], [4.026, 184], [4.044, 354], [4.071, 409], [4.073, 306],
           [4.099, 286], [4.12, 253], [4.144, 85], [4.17, 116], [4.199, 180], [4.229, 255], [4.259, 142], [4.264, 177],
           [4.295, 292], [4.307, 285], [4.338, 198], [4.37, 90], [4.399, 217], [4.429, 181], [4.454, 479], [4.457, 496],
           [4.504, 255], [4.515, 326], [4.532, 203], [4.564, 140], [4.587, 131], [4.614, 115], [4.635, 192], [4.659, 457],
           [4.695, 288], [4.732, 32], [4.748, 187], [4.786, 30], [4.798, 143], [4.831, 110], [4.863, 186], [4.873, 107],
           [4.923, 200], [4.937, 0], [4.981, 82], [5.002, 145], [5.016, 73], [5.044, 308], [5.069, 22], [5.112, 326],
           [5.127, 244], [5.174, 32], [5.2, 191], [5.231, 227], [5.265, 330], [5.292, 367], [5.324, 2], [5.343, 0],
           [5.363, 38], [5.391, 70], [5.424, 88], [5.478, 379], [5.49, 474], [5.524, 342], [5.558, 290], [5.601, 120],
           [5.632, 97], [5.636, 82], [5.672, 80], [5.726, 157], [5.74, 326], [5.786, 524], [5.8, 116], [5.842, 407],
           [5.861, 331], [5.914, 99], [5.948, 279], [5.983, 0], [6.023, 0], [6.059, 201], [6.064, 261], [6.105, 1265],
           [6.152, 248], [6.189, 117], [6.221, 178], [6.242, 22], [6.286, 3], [6.33, 226], [6.358, 265], [6.386, 200],
           [6.426, 267], [6.467, 477], [6.514, 42], [6.543, 70], [6.561, 153], [6.628, 474], [6.634, 435], [6.671, 446],
           [6.727, 191], [6.752, 332], [6.803, 63], [6.848, 0], [6.875, 254], [6.927, 300], [6.934, 330], [7.008, 156],
           [7.015, 185], [7.077, 470], [7.105, 118], [7.162, 321], [7.176, 132], [7.219, 36], [7.285, 12], [7.33, 78],
           [7.345, 172], [7.375, 58], [7.428, 0], [7.466, 91], [7.529, 158], [7.569, 638], [7.584, 451], [7.625, 203],
           [7.673, 0], [7.764, 0], [7.798, 57], [7.866, 51], [7.901, 240], [7.971, 62], [7.98, 143], [8.06, 254],
           [8.069, 252], [8.142, 433], [8.161, 126], [8.245, 404], [8.254, 350], [8.321, 51], [8.379, 78], [8.399, 367],
           [8.448, 358], [8.488, 207], [8.558, 8], [8.599, 326], [8.661, 326], [8.682, 91], [8.756, 73], [8.799, 355],
           [8.864, 253], [8.908, 392], [8.919, 354], [9.008, 606], [9.02, 270], [9.099, 118], [9.157, 132], [9.192, 53],
           [9.252, 92], [9.323, 304], [9.335, 333], [9.384, 301], [9.483, 138], [9.508, 264], [9.584, 414], [9.597, 329],
           [9.687, 0], [9.713, 183], [9.766, 0], [9.846, 274], [9.914, 53], [9.941, 220], [10.025, 271], [10.081, 322],
           [10.095, 288], [10.152, 138], [10.224, 370], [10.268, 438], [10.327, 278], [10.401, 209], [10.462, 173], [10.523, 205],
           [10.554, 44], [10.663, 82], [10.679, 7], [10.743, 0], [10.791, 81], [10.906, 7], [10.955, 247], [11.023, 357],
           [11.039, 281], [11.142, 0], [11.194, 336], [11.229, 65], [11.335, 3], [11.353, 98], [11.461, 0], [11.498, 22],
           [11.572, 240], [11.609, 201], [11.685, 110], [11.8, 90], [11.819, 0], [11.897, 298], [11.956, 92]]
      - label: "Late spectra"
        style: line
        points:
          [[2.003, 267], [2.015, 197], [2.024, 222], [2.039, 316], [2.048, 291], [2.065, 177], [2.072, 31], [2.091, 415],
           [2.092, 363], [2.112, 71], [2.126, 0], [2.136, 246], [2.142, 131], [2.154, 194], [2.175, 0], [2.183, 241],
           [2.188, 106], [2.201, 103], [2.224, 0], [2.237, 160], [2.237, 122], [2.251, 194], [2.263, 60], [2.278, 0],
           [2.3, 71], [2.301, 61], [2.316, 257], [2.334, 0], [2.355, 0], [2.374, 111], [2.387, 0], [2.418, 0],
           [2.424, 33], [2.446, 0], [2.465, 0], [2.486, 21], [2.502, 6], [2.507, 167], [2.517, 0], [2.571, 0],
           [2.583, 167], [2.598, 74], [2.609, 0], [2.621, 24], [2.646, 0], [2.651, 229], [2.671, 222], [2.682, 54],
           [2.704, 278], [2.719, 574], [2.722, 494], [2.742, 442], [2.766, 409], [2.781, 207], [2.798, 590], [2.802, 745],
           [2.822, 756], [2.84, 317], [2.855, 107], [2.877, 182], [2.881, 248], [2.908, 604], [2.926, 401], [2.927, 428],
           [2.959, 741], [2.961, 699], [2.985, 312], [2.994, 277], [3.022, 154], [3.043, 492], [3.051, 1313], [3.075, 630],
           [3.079, 604], [3.1, 135], [3.129, 14], [3.147, 797], [3.15, 930], [3.171, 719], [3.183, 446], [3.203, 452],
           [3.232, 223], [3.251, 290], [3.258, 232], [3.278, 436], [3.308, 371], [3.314, 510], [3.341, 309], [3.356, 151],
           [3.384, 391], [3.389, 460], [3.414, 237], [3.426, 281], [3.455, 299], [3.477, 236], [3.484, 290], [3.502, 250],
           [3.54, 430], [3.546, 634], [3.579, 394], [3.581, 404], [3.62, 233], [3.639, 415], [3.648, 564], [3.672, 291],
           [3.7, 512], [3.716, 553], [3.733, 539], [3.759, 430], [3.778, 374], [3.804, 329], [3.826, 328], [3.849, 380],
           [3.872, 684], [3.874, 626], [3.899, 254], [3.933, 179], [3.95, 628], [3.968, 334], [3.985, 423], [4.005, 218],
           [4.048, 267], [4.05, 261], [4.094, 310], [4.096, 230], [4.132, 274], [4.163, 0], [4.18, 456], [4.194, 361],
           [4.219, 162], [4.259, 0], [4.274, 114], [4.305, 243], [4.307, 249], [4.354, 87], [4.375, 320], [4.399, 191],
           [4.408, 48], [4.446, 0], [4.476, 209], [4.504, 321], [4.507, 322], [4.532, 0], [4.558, 0], [4.602, 43],
           [4.632, 398], [4.635, 370], [4.665, 0], [4.735, 0], [4.748, 69], [4.773, 154], [4.798, 0], [5.005, 0],
           [5.033, 74], [5.047, 150], [5.094, 0], [5.101, 40], [5.134, 0], [5.167, 371], [5.182, 234], [5.223, 40],
           [5.258, 0], [5.296, 125], [5.312, 273], [5.347, 353], [5.371, 430], [5.412, 205], [5.444, 649], [5.478, 421],
           [5.482, 478], [5.52, 224], [5.571, 313], [5.601, 662], [5.606, 711], [5.645, 889], [5.694, 413], [5.699, 458],
           [5.749, 549], [5.79, 488], [5.814, 788], [5.856, 481], [5.88, 498], [5.919, 856], [5.929, 477], [5.978, 471],
           [6.003, 614], [6.038, 631], [6.095, 697], [6.105, 1521], [6.152, 989], [6.168, 448], [6.199, 187], [6.264, 147],
           [6.303, 1117], [6.308, 977], [6.358, 900], [6.404, 539], [6.415, 313], [6.467, 273], [6.514, 527], [6.549, 661],
           [6.555, 672], [6.622, 609], [6.634, 536], [6.677, 470], [6.733, 490], [6.765, 388], [6.79, 539], [6.848, 403],
           [6.861, 305], [6.914, 597], [6.947, 315], [6.981, 528], [7.036, 304], [7.084, 512], [7.098, 705], [7.162, 654],
           [7.176, 193], [7.212, 199], [7.263, 221], [7.33, 605], [7.337, 599], [7.397, 562], [7.428, 580], [7.482, 758],
           [7.513, 625], [7.545, 112], [7.617, 379], [7.625, 446], [7.698, 536], [7.731, 267], [7.756, 318], [7.798, 148],
           [7.883, 29], [7.91, 318], [7.936, 163], [8.006, 184], [8.06, 73], [8.105, 486], [8.115, 490], [8.17, 279],
           [8.235, 696], [8.273, 632], [8.321, 415], [8.34, 447], [8.428, 552], [8.438, 503], [8.488, 375], [8.569, 97],
           [8.579, 158], [8.63, 0], [8.724, 0], [8.799, 29], [8.864, 248], [8.886, 250], [8.952, 316], [8.997, 226],
           [9.042, 439], [9.088, 170], [9.157, 270], [9.216, 405], [9.228, 633], [9.299, 520], [9.335, 289], [9.421, 53],
           [9.446, 193], [9.521, 361], [9.584, 213], [9.597, 316], [9.687, 27], [9.74, 245], [9.766, 79], [9.846, 0],
           [9.914, 0], [9.941, 60], [10.025, 28], [10.081, 378], [10.095, 570], [10.166, 97], [10.224, 237], [10.297, 269],
           [10.356, 276], [10.386, 0], [10.477, 62], [10.492, 103], [10.6, 291], [10.616, 276], [10.727, 134], [10.775, 184],
           [10.791, 343], [10.906, 294], [10.939, 407], [11.006, 243], [11.073, 136], [11.108, 172], [11.194, 621], [11.264, 181],
           [11.335, 97], [11.407, 426], [11.425, 392], [11.535, 0], [11.591, 31], [11.609, 0], [11.78, 0], [11.858, 163],
           [11.917, 273], [11.996, 692]]
---

## Findings

**HD 197906 really holds three stars. We separated their light with a method that uses no model star at all. A blind search finds the same short orbit, 6.105 days. Three spectra that must follow the orbit fit much better than two spectra that may move as they like. We also weighed the stars, which the entry did not do: each has a little more mass than the Sun.**

| | Our result | The entry |
|---|---|---|
| Short orbit | 6.1050 (6.1047 to 6.1053) days | 6.105 days |
| Shape of the short orbit | round (stretch below about 0.04) | not given |
| Half-swings of stars B and C | 63.5 (61.3 to 65.5) and 69.5 (65.8 to 73.7) km/s | about 64 and 68 |
| Half-swing of star A | 19.8 (19.1 to 20.7) km/s | 20 |
| Long orbit, without Gaia's sky positions | 1,239 (1,224 to 1,254) days | 1,235 and 1,238 |
| **Mass of star A** | **1.26 (0.90 to 1.66) Suns** | not given |
| **Mass of star B** | **1.28 (1.07 to 1.49) Suns** | not given |
| **Mass of star C** | **1.16 (1.01 to 1.33) Suns** | not given |

All our ranges are 95% ranges, from 300 fits with visits drawn at random (150 for the long orbit).

### Two stars or three?

The entry says openly that two freely moving spectra won some of its comparisons. This was the weakest point, so we tested it hardest. The numbers are the squares left over from 20,520 data points. Lower is better.

| Model | Squares left |
|---|---|
| **Three spectra on the orbit** | **18,552** |
| Three spectra, every speed free | 18,302 |
| Two spectra, every speed free (best of 44 starts) | 20,049 |
| On the orbit, without star C | 20,942 |
| On the orbit, without star B | 24,181 |
| On the orbit, without star A | 30,313 |

The model with three spectra has 378 more free numbers than the one with two, but it wins by 1,497.

We also left out one visit at a time. We learned the spectra from the other visits and then looked at the missing one. The three stars had to sit where the orbit said. The two stars could go wherever they fitted best. Three stars still won, by 598 in total and in 21 of 26 visits.

### How we weighed them

The speeds give the masses if we know how much each orbit is tilted. Gaia's sky positions give the tilt of the long orbit, 121.7 ± 0.8 degrees. That gives star A and the pair together (2.45 Suns, 2.08 to 2.81). The speeds in the short orbit then split the pair.

The short orbit must be tilted by 58 (54 to 63) degrees from face-on. The long orbit is tilted by 58.3 degrees, counted the same way. So the two orbits may lie in one plane. This is not proven: the directions could still differ, and two random orbits would agree this well about one time in seven.

## Controls

- **Blind search in halves.** We tried 4,729 periods from 1.5 to 100 days. The early and the late spectra each put 6.105 days first. Half of that period comes second both times.
- **Shuffled dates.** With the dates of the visits mixed for the short orbit, the best of three tries reaches 1,382. The right dates reach 2,738.
- **Other long orbit.** The blind search used speeds for the long orbit close to the entry's (20 and 10 km/s). With 15 and 15 it finds the same period.
- **Two visits we did not use.** Gaia had corrected these two spectra for the light of a neighbour. The entry's main fit left them out, and so did we (its second analysis used them). Our orbit foretells their lines: 506 and 726 squares are left, with 456 numbers each. Clocks that are a fifth of an orbit or more away leave at least 609 and 805.
- **Made-up spectra of two free stars.** In 40 sets, the three-star orbit always loses, by 469 to 836.
- **Made-up spectra of three stars.** In 40 sets, the three-star orbit always wins, by 2,053 to 2,443. The real spectra give 1,497, so they are not as clean as our made-up ones.
- **Planted speeds.** In 60 sets we get the speeds back to 0.1 km/s on average. They scatter by 0.3 to 0.7 km/s.
- **A fourth spectrum that stands still** improves the fit by 404 with 456 more numbers. So there is no sign of one.
- **The light we see.** Three normal dwarf stars of these masses would shine at absolute magnitude 2.36. We see 2.27, without a correction for dust.
- **The wobble on the sky.** Its size and the masses say that star A gives 46% (42 to 49) of the light. The strength of its lines says 51%.

## Tests that did not settle anything

- **Star A.** Normal dwarfs of these masses would give star A only 39% of the light. It may be heavier than 1.26 Suns, or older and swollen. The colour of the system is also redder than three such dwarfs (0.78 against 0.61 to 0.70). Dust or age could do that. We did not test which.
- **B or C?** If we swap the two stars, the fit gets worse by 237. So they can be told apart, but they are near twins.

## Limits

- These are the same Gaia spectra as in the entry. The method is new, the data are not.
- The noise levels come from a fit with three free spectra. This can favour three stars a little. The left-out visits and the made-up spectra show that it does not decide the result.
- The masses need Gaia's tilt of the long orbit. The mass of star A is the least certain, because it hangs on the small swing of the pair (10 km/s).
- Our method measures changes in speed, not the speed of the whole system. We also did not look for eclipses in TESS data.

## Next steps

A spectrograph with sharp lines could see all three stars at once. The best moments are when B and C are far apart. Examples (UTC, in the Sun's frame, ± 2 hours):

| Date | A | B | C |
|---|---|---|---|
| 28 April 2027, 13:00 | −8 | +68 | −65 |
| 1 May 2027, 13:30 | −8 | −59 | +74 |
| 4 May 2027, 15:20 | −8 | +68 | −65 |
| 7 May 2027, 16:20 | −8 | −59 | +74 |

The speeds are in km/s. Add the speed of the whole system, about 25 km/s in the entry.
