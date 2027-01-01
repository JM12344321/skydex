# A 947-day orbit predicts all four early D102 positions within 0.84″

I left out every image from 2004 and 2007 and fitted a single orbit to the other 24 nights. The **947.422-day** solution predicts all four proposed positions with errors ranging from 0.62″ to 0.84″. The original orbit missed each one by about 4″. The RMS error fell from **4.12″ to 0.70″**, an 83% reduction.

The light also favors the shorter orbit. On 451 matching exposures, the 947-day family outscored the 1,138-day family on **all five nights** beyond the 2008 and December 2024 observations. The advantage persisted when I asked each family to predict one missing season at a time.

![On the left, each of four position errors falls below 0.84 arcseconds when both years are withheld. On the right, five additional nights each give higher contrast on the 947-day path in a separate matched fit.](../../assets/uranus-subaru-2008-2024/d102-predictions.png)

## How well do the other years predict 2004 and 2007?

I excluded all nine nights from those two years before choosing starting points and optimizing the six orbital coordinates. The remaining 561 exposure entries include the original 2008 and December 2024 images. I used the four proposed sky directions only to measure the errors. The strongest light in this test was at CFHT on September 16, 2004, with contrast +2.98 at the predicted location.

| Solution | Period in days | RMS at the four positions | Data used |
|---|---:|---:|---|
| Original endpoint orbit | 947.517944 | 4.124″ | Six September 2008 directions and two December 2024 position and motion profiles |
| Both years withheld | 947.422049 | 0.702″ | Images from all other years in the main fit |
| All 33 nights | 947.406232 | 0.497″ | 735 exposure entries including the years tested |
| Earlier trial selected using 2004 | 947.350185 | 0.457″ | The two September 2004 stacks selected this path from 41 trials |

The 947.350-day trial comes closest on those four directions. The full fit favors **947.406 days** across the wider archive. August 3, 2005 still registers more light along the earlier 947.442-day path. The 947.350-day solution here reproduces row 1.1 of [the earlier scan](d102_trials.csv) to 0.000003 days.

The [four states](d102_joint_states.csv) use ICRF axes relative to the Uranus system barycentre at JD 2454710.8956283545 TDB. These are osculating periods at that epoch. The extra digits identify the calculations. The [topocentric predictions](d102_joint_predictions.csv) include light time. East and north offsets project the calculated direction onto the tangent plane of the proposed position. The RMS is the square root of the mean squared radial error.

## Which family follows the light?

I fitted each orbit to the same [451 shutter times](d102_joint_shutters.csv). The 242 exposures in September 2008 and December 2024 anchor the comparison. The other 209 exposures span four observing years. All five nights below entered this fit.

| UT date | Telescope | Exposures | 947-day contrast | 1,138-day contrast |
|---|---|---:|---:|---:|
| Sep 15, 2004 | CFHT | 50 | +2.34 | +1.24 |
| Sep 16, 2004 | CFHT | 46 | +3.56 | +2.33 |
| Oct 17, 2007 | Subaru | 17 | +2.84 | −0.01 |
| Sep 8, 2010 | CFHT | 60 | +2.46 | +0.25 |
| Nov 27, 2024 | Subaru | 36 | +3.71 | +1.58 |

The shorter family fitted at 947.39446 days and gained **13.12** in composite log score over its five-night fit. The longer family fitted at 1,138.24590 days and gained **0.91**. Their difference of **12.20** exceeds the largest difference in 1,024 paired displaced searches, **11.53**. The best single gain on either displaced path was 9.11.

For each [control](d102_joint_controls.csv), I held the five anchor nights fixed and applied the same random sky shift to both families in each additional year. Offsets were uniform in area at radii of 6–12″. Both September 2004 nights moved together. Every fit, including the real one in row zero, used 8,192 trial states and 41 historical states. I refined the two leading separated solutions and the anchor-only optimum, retaining at least the best grid score. The result also holds for the 951 shifts with support on all five additional nights for both families.

## Can one season predict another?

The shorter family scored higher in **all three withheld seasons**. Here I used the five anchor nights and four additional nights with matching exposures and full coverage at the trial positions. For each test I trained on the anchors and two of the three seasons, then evaluated the remaining season without adjusting the orbit to its images.

| Season withheld | 947-day predictive log score | 1,138-day predictive log score | Nearby shifts reaching the better score |
|---|---:|---:|---:|
| Sep 15–16, 2004 | +4.03 | +0.17 | 0 / 1,024 |
| Oct 17, 2007 | +1.69 | −0.93 | 26 / 1,024 |
| Sep 8, 2010 | +0.71 | −0.30 | 34 / 1,024 |

The [forecast table](d102_joint_forecasts.csv) uses the same 16,384 orbit samples per family for the central prediction and nearby controls. I weighted each state by the training data, averaged the likelihood ratio for the withheld images and took its natural logarithm. A positive score favors a source over background. Only the withheld images move in these controls. Each row uses a different training set, so the scores should not be summed.

October 16 has poorer coverage. Restoring it alongside October 17 still favors the shorter family, +0.73 versus −1.69, with 132 of 1,024 shifts reaching the better score. The two October nights alone give weak reciprocal predictions.

## Does the light move at the right time?

I fixed the positions predicted by the wider fit with the entire year under test omitted. For each shutter I measured the light at every forecast position from that night, preserving the shutter's seeing and trail. **On October 17, only 2 of 16,384 random assignments of positions to shutters matched or beat the actual order.** On September 16 the count was 44. Shuffling consecutive groups of four to preserve short-term correlations gave 159 and 17 respectively. The comparable individual counts on the 1,138-day path were 4,320 and 14,296.

The [timing matrices](d102_joint_timing.csv) give one row per shutter. I subtracted the median over shutters at each position, divided by the shutter's robust scatter on displaced samples, clipped contributions at ±4 and weighted by sensitivity. Missing samples contribute zero. The diagonal sum uses the true order. Cadence, masks and correlated backgrounds affect these ranks.

## What the scores measure

For each anchor night I used half the squared positive part of the standardized moving-source response. On other nights I sampled calibrated response maps at the average displacement of the orbit across the exposures. The orbit fixes the position. The log score compares a source of unknown positive brightness with background. I used unit normal noise and a half-normal amplitude with width set by the predicted contrast of a magnitude 27.4 proxy, limited to 0.08–3 and set to 2 when unavailable. Each model includes a 2% broad noise component of width 4. Masked cells contribute zero before cubic interpolation.

The [night table](d102_joint_nights.csv) marks withheld dates with training = 0. The **end** image fit sets the baseline for **same**. The original endpoint orbit in the first table used astrometric measurements. The two **joint** image fits have 735 and 684 exposure entries before local masks. The simultaneous two-year omission used 32,768 training trials per family and optimization from 16 separated starting points.

These tests favor the 947-day family over its leading competitor. The other four original families remain on record. I had examined these fields before, and nearby shifts reuse pixels. The counts describe local comparisons. October 16 still lacks clear moving light, so I retained the proposed positions as checks and kept D102 as a candidate.

## Replay

Run `python3 d102_joint_check.py` here to recompute the periods, position errors, contrast comparisons, score gains and control ranks from the saved tables. With NumPy installed, `python3 d102_joint_check.py --timing` also repeats the individual and block permutations on all five nights for both paths. These checks begin with the derived predictions and measurements. The original camera processing and orbit search require the underlying images and dynamical model.
