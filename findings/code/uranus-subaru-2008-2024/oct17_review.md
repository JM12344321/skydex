# D101 (u24108b) on October 17, 2007

**Provisional.** I see a source moving near a previously selected 664-day trajectory. I kept the orbit, candidate status and astrometry unchanged. October 16 supplies a reference image of the October 17 field. It contributes no second detection.

![D101 split stacks and reversal](../../assets/uranus-subaru-2008-2024/d101-oct17.webp)

[Fixed sky](../../assets/uranus-subaru-2008-2024/d101-oct17-sky.webp) shows four groups of 4, 4, 4 and 5 exposures on the same star grid. The endpoint marks are fixed. [Two halves](../../assets/uranus-subaru-2008-2024/d101-oct17-blink.webp) shows stacks aligned using the assumed motion. The left panel places each stack at the predicted mean time of its half. The displayed displacement in that blink is imposed by the model. Both views show filtered images with no injected light.

## What was known before the test

The orbit bank uses 2008 and December 2024 measurements, with no 2007 observations in the fit. Earlier inspection of the archive informed the choice of sample 59. Its mean position is 3.69″ from the nominal 664-day center. That center scores −0.75 using October 17 alone. The nearby historical track (selected07_map07) is only 0.23″ from sample 59. Treat both as tests of one site.

I carried forward 129 draws including the center from each of three orbit families, the historical track and three more centers, for 391 entries. The two longer-period fields have incomplete coverage. Only 16 of 129 paths in field 746 have full forward split support. Field 746B has 13 science exposures and lacks a usable October 16 reference. This night cannot exclude both alternatives.

## Image tests

I used 17 Subaru Suprime-Cam W-J-VR exposures of 400 s each. The predicted motion is −3.88″ east and −1.67″ north per hour. At each spatial frequency, I fitted a stationary sky using the empirical stellar profiles and exposure weights, projected it out of the images and trailed source model, then applied a 1.3″ Gaussian high pass. Scores measure the deviation from the median in units of 1.482602 times the median absolute deviation at translated positions. These are local contrasts. The noise has long tails.

| Fixed sample 59 | October 17 only | Including the first 16 October 16 exposures as sky reference |
|---|---:|---:|
| Forward / reverse | +4.44 / −1.66 | +5.21 / −0.49 |
| First 8 / last 9 | +3.92 / +0.79 | +4.91 / +2.94 |
| Even / odd, starting at zero | +3.11 / +3.91 | +3.86 / +4.37 |
| First predicts last / last predicts first | +1.34 / +2.94 | +3.33 / +4.93 |
| Even predicts odd / odd predicts even | +4.59 / +3.67 | +5.15 / +4.26 |
| Lowest after deleting one science exposure | +3.99 | +4.64 |

For transfers I selected the best of 29 offsets within 0.60″ at 0.20″ spacing in the training subset, then measured that exact offset in the other subset. Both science and reference images were split. The two reductions share the same science pixels. The late peak without the reference hits the edge of the grid. Both full stacks peak 0.40″ east and 0.20″ north of the fixed path. Peak scores of +5.51 and +6.09 include optimization.

I injected alternate stellar profiles along the predicted motion on displaced backgrounds with masks held fixed. At magnitude 27.2, 1,314 and 1,340 of 1,784 supported trials passed the brightness and split checks with an interior peak. Another 264 placements lacked full support. At the estimated fixed flux the 68th-percentile radial error was 0.20″ in both reductions. This conditional scatter omits prior selection and common plate errors. I also let each rate component vary by ±1.2″ per hour in 0.2″ steps. The best rates are compatible with the prediction, but too uncertain to establish a period.

## Why the result remains provisional

I required both the fixed contrast and the weakest transfer to rank in the top 1% against at least 1,000 supported translations of the full search. The newer bank has 2,048 area-uniform shifts from 4″ to 17″. Each shift moves all paths together. The comparison allows either sign, both motion directions and either reduction. The fixed menu also includes the stationary diagnostic, which has a large residual in the 746 field.

| Equal or higher maxima | October 17 only | With reference |
|---|---:|---:|
| Fixed contrast | 1,616 / 2,048 | 1,432 / 2,048 |
| Weakest transfer | 2,012 / 2,048 | 128 / 2,048 |
| Weakest transfer with common support | 1,732 / 1,784 | 99 / 1,784 |

The comparison failed. In a later, more restrictive count I asked whether one trajectory with one direction and sign could match both statistics in both reductions with positive fixed splits. Ten shifts qualified. Nine placed a path within 1″ of the sample 59 site. Shift 2082 placed sample 50 about 40″ away. All ten count. The older bank gave eight of 512, all near this site. Allowing 746B to qualify using just October 17 left the counts unchanged. The same-path rule came after the results. Overlapping shifts and previous searches make these counts unsuitable as discovery probabilities.

## Does the light follow the shutter order?

I also measured the original unwarped CCD images. I filtered each with a difference of Gaussians at the seeing width and three times that width, then evaluated each exposure at the predicted locations of every exposure. I subtracted row and column means from each matrix, preserving the grand mean correction. I divided the diagonal sum by the random-assignment standard deviation, the centered Frobenius norm divided by four for 17 exposures.

The fixed forward score is +3.95 and reverse is −1.43. Four of 8,191 shuffled orders equaled or exceeded +3.95 across three local positions, both signs and directions. The 13 JVO frames and four CADC frames separately give +3.64 and +1.70. This checks image processing at a known site. It covers fewer choices than the orbit search.

Across the supported orbit bank, the October 17-only ordering score at sample 59 was matched by 50 of 8,191 randomized orders at fixed coordinates. After optimizing the offset for both real and shuffled orders, one matched. Four of 16 cyclic reassignments also matched the optimized score. Translating the entire optimized ordering search across the field yielded 722 of 2,048 matches. The latter two tests preserve more spatial or temporal structure. These tests reuse the same photons.

## Recount the derived measurements

Run `python3 oct17_check.py` from this directory with NumPy. It checks the reported fixed scores, deletions and split results, counts exceedances from the saved search maxima, recounts retained same-path hits and repeats all 8,191 local detector permutations. The attached tables start after image processing. They omit full CCD arrays and individual maps for every shifted orbit. The script cannot refit the plates or reconstruct the complete search from raw pixels.

- `oct17_frames.csv` lists T09 identifiers, UTC shutter midpoints in MJD, predicted ICRS positions in degrees, zero-based detector coordinates and SHA-256 of each 305-square little-endian float32 crop.
- `oct17_all_paths.csv` uses local for October 17 alone and joint for the additional reference. Motion f is forward and r is reflected about the mean. Offsets are east and north in arcsec. Blank or NaN values indicate unavailable measurements. Flux is relative to a magnitude 27.2 source.
- `oct17_controls.csv` gives the maxima over each search. Row 0 is unshifted, 1–512 are the older bank and 513–2560 the newer bank. The two transfer59 columns give the corresponding single-track scores. The last column is the maximum optimized ordering statistic.
- `oct17_coherent_hits.csv` includes qualifying placements for both benchmarks. Count distinct shift indices per benchmark. E and N are relative to sample 59.
- `oct17_matrix.csv` contains six 17 × 17 arrays. Indices follow the frame table. The locations are fixed sample 59, the fitted grid offset and the earlier provisional direction. The native and timing tables refer to different searches.
- The deletions, plants and speed tables give individual omissions, injection summaries and the exploratory rate search.
