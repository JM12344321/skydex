---
id: uranus-subaru-2008-2024
name: 4 candidate moons of Uranus
batch_count: 4
short_description: Subaru images taken 16 years apart link four faint moving sources to possible moons of Uranus.
claim: Four proposed linkages connect September 2008 Subaru sources to the December 2024 tracklets u24112b, u24116a,
  u24112c and u24108b.
claim_type: link
status: candidate
kind: Uranian irregular satellite candidates
uat:
- Uranian satellites
- Irregular satellites
- Orbit determination
- Astrometry
moving: true
discoverer: James Mifflin (@JM12344321)
discovered_date: '2026-12-16'
viewer: data-plot
images:
  figure: findings/assets/uranus-subaru-2008-2024/season-tests.png
  figure_caption: Predictions for omitted seasons. The ticks mark the predicted position. The numbers give the local contrast in CFHT and Subaru stacks. Blue-grey areas lack usable data.
  cutouts:
  - src: findings/assets/uranus-subaru-2008-2024/u24112b-2007-10-16.png
    label: u24112b · 2007-10-16 · Subaru response
    crosshair:
    - 0.5
    - 0.5
  - src: findings/assets/uranus-subaru-2008-2024/u24112b-2007-10-17.png
    label: u24112b · 2007-10-17 · Subaru response
    crosshair:
    - 0.5
    - 0.5
  - src: findings/assets/uranus-subaru-2008-2024/u24116a-2007-10-16.png
    label: u24116a · 2007-10-16 · Subaru response
    crosshair:
    - 0.5
    - 0.5
  - src: findings/assets/uranus-subaru-2008-2024/u24116a-2007-10-17.png
    label: u24116a · 2007-10-17 · Subaru response
    crosshair:
    - 0.5
    - 0.5
  - src: findings/assets/uranus-subaru-2008-2024/u24112c-2007-10-17.png
    label: u24112c · 2007-10-17 · Subaru response (trial)
    crosshair:
    - 0.5
    - 0.5
  - src: findings/assets/uranus-subaru-2008-2024/u24108b-2008-09-01.png
    label: u24108b · 2008-09-01 · Subaru response
    crosshair:
    - 0.5
    - 0.5
  fov_arcsec: 5.4
  crosshair:
  - 0.5
  - 0.5
coords:
  ra_deg: 352.0488745855347
  dec_deg: -4.434681791751115
  epoch_mjd: 54710.438650358796
identifiers:
- u24112b
- u24116a
- u24112c
- u24108b
summary_rows:
- label: u24112b · R3
  value: 0.128″ RMS
- label: u24116a · R2
  value: 0.094″ RMS
- label: u24112c · D102
  value: 0.199″ RMS
- label: u24108b · D101
  value: 0.093″ RMS
viewer_data:
  plot:
    mode: scatter
    x_label: East residual (arcsec)
    y_label: North residual (arcsec)
    series:
    - label: u24112b
      points:
      - - -0.064109
        - 0.020813
      - - -0.050833
        - -0.041312
      - - 0.185715
        - -0.099916
      - - 0.047228
        - 0.077006
      - - 0.006419
        - 0.019069
      - - -0.008837
        - -0.021903
      - - -0.080314
        - -0.181135
      - - -0.029184
        - 0.081828
      - - -0.022471
        - -0.077058
      - - 0.133133
        - 0.17602
      color: '#49c8ee'
    - label: u24116a
      points:
      - - 0.007424
        - -0.117685
      - - -0.000803
        - 0.068755
      - - 0.043897
        - -0.022508
      - - -0.045755
        - 0.057908
      - - 0.017868
        - -0.031506
      - - -0.019919
        - 0.025897
      - - -0.06622
        - -0.117076
      - - -0.038829
        - -0.097434
      - - 0.016234
        - 0.096629
      - - 0.088718
        - 0.117586
      color: '#ffad5a'
    - label: u24112c
      points:
      - - -0.111364
        - -0.020539
      - - 0.185612
        - 0.104126
      - - -0.03236
        - 0.105943
      - - -0.048068
        - -0.190247
      - - -0.015138
        - -0.323051
      - - 0.021693
        - 0.324227
      - - 0.187549
        - 0.012004
      - - -0.137928
        - -0.05244
      - - 0.064675
        - 0.048706
      - - -0.114154
        - -0.00826
      color: '#bc95ff'
    - label: u24108b (D101)
      points:
      - - -0.050961
        - 0.011949
      - - 0.14121
        - -0.014051
      - - 0.094319
        - 0.018777
      - - 0.009366
        - -0.077852
      - - -0.043077
        - 0.04422
      - - -0.019042
        - -0.073515
      - - -0.047241
        - 0.060366
      - - 0.049194
        - -0.059592
      - - -0.119702
        - -0.006317
      - - 0.021734
        - -0.112928
      color: '#72d59c'
reproduce:
  command: python3 findings/code/uranus-subaru-2008-2024/check.py && python3 findings/code/uranus-subaru-2008-2024/d101_check.py && python3 findings/code/uranus-subaru-2008-2024/d102_joint_check.py && python3 findings/code/uranus-subaru-2008-2024/oct17_check.py
  files:
  - path: findings/code/uranus-subaru-2008-2024/catalog.csv
    label: Four candidate orbits and review references
  - path: findings/code/uranus-subaru-2008-2024/astrometry.csv
    label: 40 fitted positions and 4 external checks
  - path: findings/code/uranus-subaru-2008-2024/exposures.csv
    label: 2008 Subaru frame and detector identifiers
  - path: findings/code/uranus-subaru-2008-2024/satellites.csv
    label: Topocentric screen against 29 Uranian moons
  - path: findings/code/uranus-subaru-2008-2024/d101_covariance.csv
    label: D101 and u24108b covariance matrix
  - path: findings/code/uranus-subaru-2008-2024/comparison.csv
    label: D101 and D31 under 15 weighting choices
  - path: findings/code/uranus-subaru-2008-2024/withheld_dates.csv
    label: D101 and D31 date omissions
  - path: findings/code/uranus-subaru-2008-2024/stack_tests.csv
    label: 2008 exposure splits and reversed motion
  - path: findings/code/uranus-subaru-2008-2024/response_grids.csv
    label: Subaru motion and reversed-motion response maps
  - path: findings/code/uranus-subaru-2008-2024/tests.md
    label: Measurement choices, earlier checks and limits
  - path: findings/code/uranus-subaru-2008-2024/d102_predictions.csv
    label: Predictions for the four earlier D102 positions from six orbital periods
  - path: findings/code/uranus-subaru-2008-2024/hsc_transfer.csv
    label: u24112b predictions and measured centers in 2021 and November 2024
  - path: findings/code/uranus-subaru-2008-2024/hsc_frames.csv
    label: 48 Subaru HSC exposures used for the two u24112b checks
  - path: findings/code/uranus-subaru-2008-2024/season_fits.csv
    label: 13 orbit fits with one observing season left out
  - path: findings/code/uranus-subaru-2008-2024/omitted_positions.csv
    label: 40 withheld centers and their prediction errors
  - path: findings/code/uranus-subaru-2008-2024/early_images.csv
    label: CFHT and Subaru scores at the withheld positions, with split stacks and paired controls
  - path: findings/code/uranus-subaru-2008-2024/early_grids.csv
    label: 12 local response grids centered on the predictions
  - path: findings/code/uranus-subaru-2008-2024/models.csv
    label: Fitted state vectors for the expanded arcs and competing identifications
  - path: findings/code/uranus-subaru-2008-2024/model_residuals.csv
    label: Position errors and contributions to chi-square by observation block
  - path: findings/code/uranus-subaru-2008-2024/native_models.csv
    label: Six paths tested in September 2021 and November 2024
  - path: findings/code/uranus-subaru-2008-2024/native_controls.csv
    label: Signed image scores at 200 offsets on each night
  - path: findings/code/uranus-subaru-2008-2024/december_labels.csv
    label: Original December measurements and simultaneous tracklet separations
  - path: findings/code/uranus-subaru-2008-2024/identity.csv
    label: D101 and D31 fitted to both December tracklets
  - path: findings/code/uranus-subaru-2008-2024/endpoints.csv
    label: Holding the early 2008 positions fixed and varying September 29
  - path: findings/code/uranus-subaru-2008-2024/shared_light.csv
    label: Two-source fits on September 1 and 2
  - path: findings/code/uranus-subaru-2008-2024/late_light.csv
    label: Separate September 29 profiles and split images
  - path: findings/code/uranus-subaru-2008-2024/november_models.csv
    label: Fixed scores for 16 predicted paths on November 27
  - path: findings/code/uranus-subaru-2008-2024/november_splits.csv
    label: Motion reversal, halves and interleaved exposures
  - path: findings/code/uranus-subaru-2008-2024/november_controls.csv
    label: Each model at each comparison position
  - path: findings/code/uranus-subaru-2008-2024/november_frames.csv
    label: 36 exposures per candidate with computed positions and contributions
  - path: findings/code/uranus-subaru-2008-2024/november_grids.csv
    label: Full and split response grids on each published forecast
  - path: findings/code/uranus-subaru-2008-2024/november_peaks.csv
    label: Measured peak offsets in the full and split images
  - path: findings/code/uranus-subaru-2008-2024/node1474.csv
    label: D101 with an additional October 2007 constraint
  - path: findings/code/uranus-subaru-2008-2024/saved_vectors.csv
    label: Archived Find_Orb states for forecast checks
  - path: findings/code/uranus-subaru-2008-2024/saved_forecasts.csv
    label: Replayed forecasts including the four December comparisons
  - path: findings/code/uranus-subaru-2008-2024/registration.csv
    label: Fixed positions on September 2021 and November 2024 maps
  - path: findings/code/uranus-subaru-2008-2024/november_reference.csv
    label: Two archived trajectories measured in the original frames
  - path: findings/code/uranus-subaru-2008-2024/november_transfers.csv
    label: Transfer of one pointing group’s peak to the other
  - path: findings/code/uranus-subaru-2008-2024/d102_august_matrix.csv
    label: August 3, 2005 responses at all seven predicted positions
  - path: findings/code/uranus-subaru-2008-2024/d102_august_offsets.csv
    label: Seven exposure responses at the forecast and 3,072 offsets
  - path: findings/code/uranus-subaru-2008-2024/d102_august_subsets.csv
    label: August 3 splits by time and detector, plus every single exposure omission
  - path: findings/code/uranus-subaru-2008-2024/d102_august_controls.csv
    label: Six predicted paths at the same August 3 sky offsets
  - path: findings/code/uranus-subaru-2008-2024/d102_sky_tests.csv
    label: Forward, reversed and stationary stacks for 2002 and 2005
  - path: findings/code/uranus-subaru-2008-2024/d102_sky_frames.csv
    label: Predicted coordinates and individual exposure responses in 2002 and 2005
  - path: findings/code/uranus-subaru-2008-2024/d102_reference_frames.csv
    label: August 2005 and autumn 2002 detector coverage and reference fields
  - path: findings/code/uranus-subaru-2008-2024/d102_trials.csv
    label: Forty-one local orbit fits and the September 2004 selection scores
  - path: findings/code/uranus-subaru-2008-2024/d102_timeline.csv
    label: Nightly checks of the trial selected with the 2004 images
  - path: findings/code/uranus-subaru-2008-2024/d102_joint_review.md
    label: D102 position predictions and comparison of two orbital families
  - path: findings/code/uranus-subaru-2008-2024/d102_joint_states.csv
    label: Four Uranus-relative states for the D102 position comparison
  - path: findings/code/uranus-subaru-2008-2024/d102_joint_predictions.csv
    label: D102 forecasts and offsets from four proposed directions
  - path: findings/code/uranus-subaru-2008-2024/d102_joint_shutters.csv
    label: 451 matching shutter midpoints for the two D102 families
  - path: findings/code/uranus-subaru-2008-2024/d102_joint_nights.csv
    label: D102 image scores by fit and night, including withheld dates
  - path: findings/code/uranus-subaru-2008-2024/d102_joint_controls.csv
    label: Paired D102 orbit searches at 1,024 sky displacements
  - path: findings/code/uranus-subaru-2008-2024/d102_joint_forecasts.csv
    label: D102 scores for three withheld seasons and 1,024 nearby tracks
  - path: findings/code/uranus-subaru-2008-2024/d102_joint_timing.csv
    label: D102 shutter timing tests with the year being tested left out
  - path: findings/code/uranus-subaru-2008-2024/d102_joint_check.py
    label: Check D102 periods, angular errors, nightly contrasts and forecast ranks
  - path: findings/code/uranus-subaru-2008-2024/d101_review.md
    label: Testing the longer D101 orbit and limits of this comparison
  - path: findings/code/uranus-subaru-2008-2024/d101_orbits.csv
    label: Six fitted states for two D101 holdouts
  - path: findings/code/uranus-subaru-2008-2024/d101_tracks.csv
    label: D101 and two alternatives at 85 shutter midpoints
  - path: findings/code/uranus-subaru-2008-2024/d101_stacks.csv
    label: Fixed contrasts, splits and artificial sources
  - path: findings/code/uranus-subaru-2008-2024/d101_controls.csv
    label: D101 forward and reversed contrasts at 2,048 displacements
  - path: findings/code/uranus-subaru-2008-2024/d101_motion.csv
    label: D101 and u24108b fits at 48 displaced positions
  - path: findings/code/uranus-subaru-2008-2024/d101_check.py
    label: Recount the D101 holdouts and common controls
  - path: findings/code/uranus-subaru-2008-2024/oct17_review.md
    label: D101 on October 17, 2007 and limits of the search
  - path: findings/code/uranus-subaru-2008-2024/oct17_check.py
    label: Repeat detector permutations and recount the October 17 controls
  - path: findings/code/uranus-subaru-2008-2024/oct17_frames.csv
    label: October 17 exposure identifiers and sample 59 predictions
  - path: findings/code/uranus-subaru-2008-2024/oct17_all_paths.csv
    label: Fixed scores and split tests for 391 tracks
  - path: findings/code/uranus-subaru-2008-2024/oct17_controls.csv
    label: Maxima at each sky displacement
  - path: findings/code/uranus-subaru-2008-2024/oct17_coherent_hits.csv
    label: Placements matching the same-path criteria
  - path: findings/code/uranus-subaru-2008-2024/oct17_matrix.csv
    label: Filtered detector measurements by exposure and predicted location
  - path: findings/code/uranus-subaru-2008-2024/oct17_native.csv
    label: Detector contrasts by archive source
  - path: findings/code/uranus-subaru-2008-2024/oct17_deletions.csv
    label: Single-exposure omission tests
  - path: findings/code/uranus-subaru-2008-2024/oct17_timing.csv
    label: Random and cyclic timing controls
  - path: findings/code/uranus-subaru-2008-2024/oct17_plants.csv
    label: Artificial source recovery and positional scatter
  - path: findings/code/uranus-subaru-2008-2024/oct17_speed.csv
    label: Apparent motion and injection errors
  - path: findings/code/uranus-subaru-2008-2024/check.py
    label: Check residuals, satellite distances, predictions, response grids and fit statistics
  repo: https://github.com/JM12344321/ObjectStorage/tree/52dbaded9e9de8badd140265c974fad95f74c30bba1229105b900c6edbbae836
  data_inputs: Subaru Suprime-Cam o08317, MPC T09 tracklets from 2–3 December 2024, archival CFHT and Gemini checks.
    See d102_sky_frames.csv and d102_timeline.csv for the archival D102 tests. See exposures.csv for 2008 and hsc_frames.csv for the u24112b test. See november_frames.csv for the D101 and D102 tests. The extended fits also use archival
    directions from CFHT (2004), Cerro Paranal (2005), Subaru (2007) and Gemini North (January 2025).
credit:
  observed_by: Subaru Telescope, NAOJ. D. Jewitt and R. Stevenson (2008), S. S. Sheppard and collaborators (2024). CFHT
    and Gemini North archival teams.
  measured_by: James Mifflin (archival stacks) and the original T09 observers (2024 astrometry).
  found_by: James Mifflin (archival linkages, with AI assistance). K. Ly drew attention to the 2024 tracklets.
data:
  survey: Subaru Suprime-Cam and Hyper Suprime-Cam, MPC, CFHT MegaCam, ESO Cerro Paranal, Gemini North
  release: Public archive and MPC tracklet records
  usage_rules: Derived measurements and response maps. Credit the original observing teams, Subaru Telescope, SMOKA,
    CFHT, CTIO, NOIRLab, ESO, Gemini and the Minor Planet Center.
known_check:
  date: '2026-12-20'
  sources:
  - JPL DE440s and URA117, URA182, URA184
  - MPC WAMO
  - Skydex
  - MPML
  result: No match to the nominal positions of 29 Uranian satellites. The nearest was Setebos at 33.17 arcsec. The four
    tracklets were previously reported. The proposed associations were discussed on MPML.
reported_to: MPC helpdesk review requests TNONSHLP-300, TNONSHLP-297, TNONSHLP-298 and TNONSHLP-301, respectively.
---

## Plain-language summary

A 947-day orbit for **D102 (u24112c)** predicts all four proposed positions in 2004 and 2007 to within 0.84″ when I leave both years out. It also beats the 1,138-day alternative on all five additional nights in a separate fit to the same exposures.

For **u24112b**, an orbit based on 2004, 2007 and 2008 predicts where faint sources appear in both 2021 and 2024 to within 0.3″. **u24116a** also fits several seasons. For **u24108b**, the 664-day **D101** orbit predicts both December nights to within 0.27″ when given the September 2008 positions and rates and one November 2024 position. Two longer orbits miss by more than 5″.

## Introduction

I [discussed these four matches on MPML](https://groups.io/g/mpml/topic/evaluate_four_candidate_moons/122785537). At Gioele Cerati’s suggestion I tested 8,397 archival paths against seven tracklets. Of 956 groups sharing the first two nights, 403 matched at least one tracklet. Moving the tracklets two arcminutes in opposite directions gave 403 and 425 matches. A close fit alone tells us little.

## Methods

I shifted and stacked Subaru images from September 1, 2 and 29, 2008. The plot shows observed minus computed positions for six measurements from those nights and four from December 2–3, 2024.

I added archival positions and left out one observing season at a time. I knew the December tracklets when choosing the earlier matches. These tests are retrospective.

## Results

| Tracklet | 2008 source | Frames | Reference period | Radial RMS |
| --- | --- | ---: | ---: | ---: |
| u24112b | R3 | 165 | 681 d | 0.128″ |
| u24116a | R2 | 191 | 2,247 d | 0.094″ |
| u24112c | D102 | 193 | 1,138 d | 0.199″ |
| u24108b | D101 | 195 | 664 d | 0.093″ |

**u24112b.** Adding the two CFHT nights in 2004 made the biggest difference in November. I compared two forecasts with the same Subaru measurements. Both fits excluded all 2021 and 2024 observations.

| Night tested | Exposures | Miss using 2007–08 | Miss including 2004 |
| --- | ---: | ---: | ---: |
| 8 Sep 2021 | 12 | 0.507″ | 0.090″ |
| 27 Nov 2024 | 36 | 3.147″ | 0.282″ |

The fixed positions scored +4.22 in September and +5.30 in November. The second half of September scored only +1.83. Of 34,800 nearby pairs, 82 matched the combined score. All 82 used just two November offsets. None matched both nights separately.

**u24116a.** Leaving out 2004, 2005, 2007 or 2008 in turn gives prediction errors of 0.115″, 0.229″, 0.164″ and 0.181″ RMS. Leaving out December 2024 and January 2025 together gives 0.644″ RMS.

### Which December tracklet fits D101?

**u24108b** fits the complete September 2008 sequence much better than **u24108a**. Using six half-stack positions and the December positions and rates gives χ² of 14.08 for b and 92.65 for a, each with 14 degrees of freedom. Both tracks appear in the same December images about 145″ apart. The alternatives for a reuse D101’s first two nights and switch to a different September 29 source. I cannot separate two sources on the first two nights.

For **u24108b**, the nightly position and rate fits favor D101 over D31 (χ² 14.30 versus 46.56). Giving ten directions equal 0.20″ errors favors D31 slightly (7.48 versus 5.37). This comparison is separate from the [906-day D31 proposal](https://skydex.org/d31-subaru-2008).

### A November test

I tracked each orbit through 36 Subaru exposures on November 27, 2024. I left that night out of the fits. Each score measures local image contrast at the predicted position, before searching nearby.

| December tracklet and orbit | All 36 | First 18 | Last 18 | Motion reversed |
| --- | ---: | ---: | ---: | ---: |
| u24108b · D101, 664 days | +4.11 | +3.53 | +3.11 | −0.85 |
| u24108b · D31, 948 days | +1.66 | +1.06 | +0.69 | −1.27 |
| u24112c · D102, 947.52 days | +3.15 | +4.67 | +2.09 | +0.26 |
| u24112c · D102, 1,138 days | +1.14 | +1.46 | +0.72 | +0.02 |

**D101.** The peak lies 0.22″ from the prediction. The two halves put it 0.20″ apart. None of 89 nearby shifts scored as high when I tested both profile orbits at each shift.

**D102.** The 947.52-day fit leads all six periods. Its peak lies 0.16″ from the prediction, but the two halves put it 0.44″ apart. Eight of 148 shifts did as well with the same six choices. This fit using only 2008 and December 2024 misses four proposed positions in 2004 and 2007 by 4.12″ RMS. The original October 16 map was masked at the prediction.

### D101 and the 746-day alternative

I also moved the four u24108b positions to 48 other places on the sky and refitted each path to D101. One shifted path fitted the ten positions better. When I used the motion measured within each night as well, the real track ranked first. Its χ² was 14.30, compared with 19.69 for the best shifted track. The lead narrowed when I increased the assumed errors. These controls test chance matches to this candidate.

A longer orbit can fit a short arc almost as well. I used the three September 2008 nights and one provisional position from November 27, 2024, then held both December nights out of the fit. The training χ² values were 4.89 for D101 and 4.89 and 6.12 for two solutions near 746 days. Each fit had eight degrees of freedom.

| Withheld night | D101 error | D101 contrast | Longer orbit A | Longer orbit B |
|---|---:|---:|---:|---:|
| Dec 2 | 0.15″ | +7.21 | 5.61″ / −0.79 | 7.54″ / +1.51 |
| Dec 3 | 0.26″ | +6.54 | 6.67″ / +0.38 | 9.10″ / −0.03 |

The last two columns give position error and contrast. Both halves of both December nights show light at the fixed D101 predictions. No common displacement out of 1,348 with coverage for all three orbits matched D101’s weaker-night lead over the better alternative. The displacements overlap.

**This is a retrospective test.** I had used the proposed linkage to find the November source and identify the orbits to test. A fit using earlier images alone still missed the December light. The result favors D101 over these two alternatives. I have kept the candidate status and added no astrometry. [Prediction maps](https://github.com/dexes-org/skydex/blob/main/findings/assets/uranus-subaru-2008-2024/d101-held.png) · [Methods and limits](https://github.com/dexes-org/skydex/blob/main/findings/code/uranus-subaru-2008-2024/d101_review.md)

### D101 on October 17, 2007

I tested 17 Subaru exposures along a 664-day path selected in earlier work. The nominal orbit center missed the light. At the selected path, the contrast was +4.44 forward and −1.66 in reverse. The first eight exposures scored +3.92 and the last nine only +0.79. Using October 16 to estimate the background raised those scores to +4.91 and +2.94.

**The full search failed my 1% cutoff.** With the reference images, 128 of 2,048 displaced searches matched the weakest split prediction. I then asked how often one path matched both the full stack and the split predictions in both reductions. Ten shifts qualified. Nine landed within 1″ of the same source.

I kept this as a provisional lead and added no position to the orbit.

[Split stacks](https://github.com/dexes-org/skydex/blob/main/findings/assets/uranus-subaru-2008-2024/d101-oct17.webp) · [Fixed sky](https://github.com/dexes-org/skydex/blob/main/findings/assets/uranus-subaru-2008-2024/d101-oct17-sky.webp) · [Motion-aligned blink](https://github.com/dexes-org/skydex/blob/main/findings/assets/uranus-subaru-2008-2024/d101-oct17-blink.webp) · [Detector checks and limits](https://github.com/dexes-org/skydex/blob/main/findings/code/uranus-subaru-2008-2024/oct17_review.md)

### D102 on August 3, 2005

The same 947.52-day orbit ranked first on August 3, 2005 and November 27, 2024. I fitted all six orbits to September 2008 and December 2024 alone.

I subtracted the August 2 sky. All seven August 3 exposures contributed positive light at the prediction. The stack scored +2.42, compared with −1.34 for the 1,138-day orbit. Only 9 of 5,040 time assignments matched or beat the actual order. At 239 of 2,458 nearby shifts, at least one of the six orbits did as well.

September 1 was the best lead in 2002. It weakened after sky subtraction. I added no positions from either year. The [46-night record](https://github.com/dexes-org/skydex/blob/main/findings/code/uranus-subaru-2008-2024/d102_timeline.csv) tests a nearby 947.35-day solution selected with the two September 2004 nights.

### A 947-day orbit predicts all four earlier D102 positions

I removed every 2004 and 2007 image before fitting the orbit. The remaining images give a period of **947.422 days**. At the four proposed positions the RMS error fell **83%, from 4.12″ to 0.70″**, relative to the orbit based on 2008 and December 2024 alone.

| Night | 2008 and December 2024 only | Both earlier years withheld | Contrast at the withheld prediction |
|---|---:|---:|---:|
| Sep 15, 2004 | 4.00″ | 0.67″ | +0.78 |
| Sep 16, 2004 | 3.97″ | 0.65″ | +2.98 |
| Oct 16, 2007 | 4.16″ | 0.84″ | −0.39 |
| Oct 17, 2007 | 4.34″ | 0.62″ | +1.57 |

**Which orbit best follows the light?** I refitted both families to the same 451 exposures. The 947-day fit gave higher contrast on **all five additional nights** across 2004, 2007, 2010 and 2024. The largest difference came on October 17 at Subaru, +2.84 versus −0.01. The shorter orbit gained 13.12 in log score over its five-night fit, compared with 0.91 for the longer one. The best of 1,024 displaced searches reached 9.11.

The 947-day family also predicted the images better in **each of three separate tests** withholding 2004, 2007 or 2010. On October 17, only 2 of 16,384 random assignments of predicted positions to exposures matched the actual timing. Shuffling groups of four exposures gave 159 matches.

With all 33 nights included, my preferred orbit has a period of **947.406 days**. These tests are retrospective. October 16 remains weak, so I kept the candidate status and added no astrometry.

[Position errors and nightly contrasts](https://github.com/dexes-org/skydex/blob/main/findings/assets/uranus-subaru-2008-2024/d102-predictions.png) · [Season forecasts, motion tests and controls](https://github.com/dexes-org/skydex/blob/main/findings/code/uranus-subaru-2008-2024/d102_joint_review.md)

## Discussion

For each season in the [2004 and 2007 stacks](https://github.com/dexes-org/skydex/blob/main/findings/assets/uranus-subaru-2008-2024/season-tests.png), I shifted both nights together and compared the weaker night. For u24112b and u24116a, none of 1,595–2,048 usable shifts per test matched the predicted location. These overlapping controls measure local contrast. The [test notes](https://github.com/dexes-org/skydex/blob/main/findings/code/uranus-subaru-2008-2024/tests.md) give the split results and limits.

## Corrections

2027-01-02 UTC. Added October 17, 2007 split stacks, detector measurements and search controls for D101 (u24108b). The four reference orbits, candidate status and astrometry are unchanged.

2027-01-01 UTC. Added D102 predictions with both early years withheld, separate forecasts for three seasons, shutter timing tests and the comparison on 451 matching exposures. The four reference orbits and candidate status are unchanged.

2027-01-01 UTC. Added the u24108b motion comparison at 48 sky displacements and the limits of the native Find_Orb check. The reference orbit and astrometry are unchanged.

2027-01-01 UTC. Added the D101 comparison with two solutions near 746 days and the withheld December tests. The original four reference orbits and candidate status are unchanged.

2026-12-31 UTC. Added D102 checks for 2002 and 2005.

2026-12-31 UTC. Added the D101 identification tests, November stacks for D101 and D102, and local controls for u24112b and u24116a. The original plot and four reference orbits are unchanged.
