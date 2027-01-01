# D101 and u24108b

This comparison asks which orbit predicts the light of the same proposed object. The two longer orbits belong to a family near 746 days at the December 2024 epoch. They are separate solutions for u24108b. They do not refer to D31, D102 or S/2023 U 1.

## Fit and prediction

I encountered the longer solutions when I used a short 2024 arc and one September 2008 position. I refitted all six state coordinates under the same force model and weights on each branch. The model integrates motion relative to the Uranian system with separate satellite masses, Uranus’s oblateness, solar and planetary perturbations and topocentric light time. The state columns give relative position in au and velocity in au/day in ICRF axes, with epoch in JD TDB. Periods are instantaneous Keplerian values using the combined Uranian gravitational parameter. The joint-fit periods at JD 2454710.5 were 663.986, 747.094 and 747.410 days. At JD 2460647.3714265 they were 662.982, 745.779 and 746.038 days. The 664-day label is historical.

* The joint fits use three September 2008 and two December 2024 nightly position and rate profiles. They give χ² of 14.30, 468.07 and 623.40 for 14 degrees of freedom. Adding 0.40″ in quadrature to each diagonal component reduces these to 0.36, 4.93 and 6.55. Formal discrimination depends on the error model. November 27 was excluded. The November position lies 0.22″, 6.99″ and 7.51″ from the respective predictions.
* The Nov27 fits use the three September profiles and one provisional November position with 0.20″ per coordinate. The position is the earlier local D101 peak, averaged over 36 shutter times. The measured shift from the prior prediction was −0.1444″ east and +0.1644″ north. I used no December measurements in the objective. The starting branches and November identification retain historical knowledge of December. Each reported error is the radial difference at the nightly position component, evaluated through the observation times. The tests do not provide an independent prediction of the entire 2024 apparition.

## Images and controls

The 85 shutter midpoints identify the Subaru Hyper Suprime-Cam exposures at T09. I used CCD 50 on November 27 and CCD 42 on December 2 and 3, with 36, 24 and 25 exposures. The tracks file gives MJD UTC and predicted topocentric RA and declination in degrees for the out-of-fit model on each night. These predictions are not observations. The September inputs refer to the same 195 exposures as the main finding.

I registered the images to a stellar reference, modeled stationary light with empirical stellar profiles and filtered each exposure along the predicted path including shutter smear. I measured the response at the fixed position without shifting toward a peak. I repeated the subtraction separately on each chronological half and alternating exposure set. Reversal reflects the position sequence about the mean and reverses the velocity. The sky treatment and controls differ from the earlier +4.11 November reduction of the same exposures. The new November contrasts are +5.09, −1.11 and +0.92. On the 19 shutters common to the three paths they are +3.57, −0.81 and +1.30. The edge truncates the second long track. Its full reversal and late split lack sufficient information.

Each local contrast subtracts the median at supported sky displacements and divides by 1.4826 times the median absolute deviation. Each test requires at least four contributing frames, 65% of nominal information and 100 supported displacements. Blank cells indicate insufficient support. East and north offsets are in arcseconds. The same 2,048 displacements sample radii of 3.25–7.85″ uniformly in area. The target is row zero. A large contrast is not a Gaussian significance.

I added trailed artificial sources with a separate empirical profile to the registered images and repeated the subtraction. At a 27.4 magnitude proxy the gains at the four December alternative positions range from 7.23 to 8.14 local units. The stacks file includes the median gain among supported sites on two rings at 4.8″ and 7.1″. These tests do not simulate extra shot noise or establish absolute magnitudes.

The fixed December contrast difference uses the lower score on the two dates for each orbit, then subtracts the larger of the two alternative minima from the D101 minimum. None of 1,348 displacements with all six measurements available reaches the observed difference of 6.57. Repeating the comparison against the stronger alternative separately each night gives a minimum lead of 5.70 with the same count. In the three-night test allowing all three families, both signs and both motion directions, eight of 1,248 displacements match or exceed the target when each comparison is restricted to paths available at both locations. The observations overlap across tests.

## What remains uncertain

A search over 15,940 local September 2008 profile states using earlier images through 2021, including a two-night July 2014 difference, gave 629 states with coverage in every training image group. Its highest-scoring track missed the three 2024 centres by 0.98″ RMS. It gave +1.84, −1.38 and −0.40. Some earlier archival light follows the 664-day family, but the October 2007 and July 2014 reductions are sensitive to stationary light. I have not promoted these to positions. I could not recover all three September dates from the 2024 measurements alone.

The accompanying calculation checks the tabulated orbit errors, fixed contrasts, injection gains and shifted comparisons. It does not reduce the detector data or rerun the fits. The counts apply to the named comparisons only. Neither the original search across thousands of candidate tracks nor subsequent choices of model and sky treatment are independent trials. No discovery probability follows from these counts.

## A check specific to u24108b

I kept D101 fixed and rotated the four T09 directions of u24108b to 16 bearings at each of 60, 120 and 240 arcseconds. The motion table uses the archive's field order. I refitted each of the 61 available starting orbits across the true and 48 shifted fields and took the lowest converged cost per field. I compared the ten published directions with a second reduction using position and angular rate on each of the five nights. Each fit has 14 degrees of freedom. The two reductions share the exposures.

For the rate test I recovered each rotation from the four directions and applied it to the December reference positions at the actual shutter times. I mapped the tangent components back to the original local basis before applying the measurement matrices and covariances. The control moves the measured track. It makes no claim that another object exists at the shifted location.

* With positions alone, field 24 gave χ² 5.02 compared with 6.06 for the real field. With nightly positions and rates it gave 22.96 against 14.30. Field 18 was the closest competitor at 19.69.
* Adding independent floors of 0.10″ in position and 0.10″ per hour in rate gave 3.63 for the real field and 4.28 for the best control. Neither weighting gives a calibrated probability. This is a follow-up on a selected target, with a finite set of starting orbits.
* Dropping one night at a time from the five profiles gave position errors of 0.045″, 0.125″ and 2.543″ in September 2008 and 0.151″ and 0.177″ in December 2024. The September 29 prediction missed the light. These tests keep both apparitions in the training data.

Three starts of the six-parameter fit to the ten directions converged near 663.991 days with radial RMS 0.094″. The two longer solutions gave 0.408″ and 0.441″. These results use the separate numerical integrator, parametrized by position, velocity direction and period. In the native Find_Orb runs I could reproduce the first longer solution using all ten directions. I could not reproduce the 664-day solution with all ten retained. The published reference orbit is unchanged.

The compact script verifies the per-night sums and rankings using the tabulated costs. It does not refit the 61 trajectories.
