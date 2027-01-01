# D102 and u24112c with 2004 and 2007 withheld

The original 947.52-day path misses four proposed positions by 4.12″ RMS. Can the other images predict those positions without using either year? I removed every 2004 and 2007 exposure from the score before choosing starting points and fitting the orbit. The refit lands 0.70″ RMS away. Only September 16 shows much light at the withheld prediction. I retained D102 as a candidate and adopted no new positions.

## Four different questions

| Solution in the tables | Osculating days | Four-direction RMS | What entered the fit |
|---|---:|---:|---|
| endpoint | 947.517944 | 4.124″ | Six 2008 directions and two December 2024 position and motion profiles |
| trial_2004 | 947.350185 | 0.457″ | An earlier scan along one uncertainty direction, selected using both September 2004 stacks |
| joint | 947.406232 | 0.497″ | 735 exposure entries across 33 nights, including the test years |
| omit_2004_2007 | 947.422049 | 0.702″ | All 2004 and 2007 nights removed together, including October 9–13 |

The trial reproduces the 1.1 row of [the earlier scan](d102_trials.csv) to 0.000003 days. The 0.457″ result uses selection data. No fit here takes the four proposed directions as observations. Each row in [predictions](d102_joint_predictions.csv) gives the proposed and predicted topocentric equatorial directions in degrees. The east and north offsets project the calculated unit direction on the tangent plane of the proposal. RMS is the square root of the mean squared radial error over the same four dates.

[States](d102_joint_states.csv) are relative to the Uranus system barycentre in ICRF axes at JD 2454710.8956283545 TDB. The force model and the observer light-time calculation move each state to the exposure times. The orbital period calculated from two-body energy at that epoch varies under perturbations. The decimals identify the calculations. Data selection alone shifts the period by more than 0.01 days.

## Image comparison

I fitted the three September 2008 and two December 2024 endpoint nights using moving point-source filters on individual exposures. Each endpoint contributes half the square of its positive standardized response, or zero for a negative one. The other nights use calibrated response maps at the mean displacement of the predicted shutter path. The orbit sets all sky positions. There is no peak recentering. Masks, template subtraction and calibration differ across cameras, so contrast is a local diagnostic.

For each additional night the moving model adds a positive amplitude drawn from a half normal to unit normal background noise. Its width is the expected contrast at a magnitude proxy of 27.4, clipped to 0.08–3, or 2 if missing. The moving and background models both mix in 2% broad noise of width 4. The score uses the log density ratio. Masked cells contribute zero before cubic interpolation. The two-year omission used 32,768 trial states per family and bounded six-coordinate optimization from 16 separated training peaks. The other period family gave 1,138.230 days in this test.

The [night table](d102_joint_nights.csv) uses family labels 947 and 1138. A training flag of zero marks withheld responses. Blank contrasts indicate unavailable support. The endpoint-only image fit called **end** supplies the baseline for **same**. It differs from the earlier astrometric endpoint row above. The unrestricted image fits called **joint** have different footprints, with 735 and 684 exposure entries before local masks. August 3, 2005 still favors the earlier 947.442-day path over the joint fit.

## Comparing the same exposures

The [451 shutter midpoints](d102_joint_shutters.csv) in UTC MJD include 242 endpoint exposures, 50 and 46 at CFHT on September 15–16, 2004, 17 at Subaru on October 17, 2007, 60 at CFHT on September 8, 2010 and 36 at Subaru on November 27, 2024. This separate comparison includes 2004 and 2007. It excludes the compromised October 16 field. Both families have the same exposure times. They can encounter different stars and detector masks.

| Family | Fitted days on these exposures | Gain over its own five-night image fit |
|---|---:|---:|
| Short | 947.39446 | +13.11685 |
| Long | 1,138.24590 | +0.91379 |

Trial zero in [controls](d102_joint_controls.csv) is the real path. I kept the endpoints fixed and shifted the other maps by an area-uniform offset 6–12″ from the prediction, independently by calendar year. The two families share each shift. The two September nights move together. Each search used 8,192 trial states and 41 historical states followed by continuous optimization from two separated grid maxima and the endpoint optimum. I retained the best score including the grid.

The largest gain across both families at any displacement was 9.11313. In 951 of 1,024 trials both fitted paths retained support on all five additional nights. The remaining controls do not change the ranking. These positions overlap. The local searches cannot account for the prior choice of candidates, nights, families or processing. No discovery probability or odds of identification follow from the ranks.

The earlier four other period families remain available. Only the two leading families received this matched comparison. A background residual, unrelated moving object or noise can contribute to any provisional night. The forecast accuracy alone cannot establish a second multi-night recovery.

## Checking the tables

Run `python3 d102_joint_check.py` in this directory with the Python standard library. It checks the periods from the Cartesian states, recomputes all 16 radial errors and four RMS values, compares the shutter lists, sums nightly scores and counts control exceedances. The tables contain fitted predictions and filtered measurements. Rebuilding the detector reductions, numerical propagations and optimization requires the original images and models. The checker does not rerun those steps.
