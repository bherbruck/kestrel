# Kestrel GT | Articulated coilover

Open spring_lab.scasm in SolidCraft. Keep the components folder beside it. The lab reuses the GT damper dimensions with material assignments specified for this bench model. Its stroke limits apply only to this isolated setup.

## Try both studies

- **Spring travel** cycles the lower seat through +20 and -20 mm from the neutral position. Drive the Stroke slider directly for up to 22 mm of compression or extension. The red half turns move with the damper. The upper damper stays fixed.
- **Pulse response** replays the sampled output of a separate SolidCraft dynamics calculation. The animation runs at roughly one tenth of real time. Watch the seat settle under load, rebound past neutral and return. Both GIFs were rendered with SolidCraft's headless GPU renderer.

## Mechanism

The 259 mm seat gap at neutral contains 16 rigid half turns with a wire diameter of 13 mm. Each arc is a torus split through its axis, then inclined at the working pitch. Its projected chord is 84 mm at neutral and the center height changes by 15.375 mm across each arc. Each adjacent circular end face shares an axis with the next. The 15 cut joints and both seat pivots are revolute joints. The first pivot drives the internal pivot angles at alternating ratios of -2 and +2. The foot pivot closes the loop through the slider. This preserves both end contacts without scaling or swapping the geometry.

The ideal pivots approximate the changing pitch of a continuous spring in CAD. They represent no physical pin hardware. Adjacent segment faces intentionally touch. No wire stress, fatigue, coil end grinding, spring preload or shock tuning is modeled.

## Checks

- travel.csv covers 45 poses over the full isolated slider range in 1 mm increments. The spring spans 281 mm at full extension and 237 mm at full compression. Each pose has 26 closed bodies, zero reported overlaps, zero unchecked pairs and zero joint conflicts. The seat gap error and the mismatch between adjacent segment heights stayed below 0.00001 mm.
- coil_clearance.csv compares the 105 nonadjacent arc pairs in the two limit poses and at neutral. The smallest distance was 14.62 mm at full compression.
- pulse.csv contains 226 samples from a 0.45 s SolidCraft motion.simulate run, with a 0.5 ms integration step and a 2 ms sample interval. The no-gravity bench model uses SolidCraft steel for the spring, rod, collar, stem and bushings, plus aluminum for the plates, gland, body and lock ring. A linear joint spring supplies an illustrative 30 N/mm rate and 0.14 N s/mm damping. A 250 N pulse reaches full load in 40 ms, holds to 170 ms and reaches zero at 190 ms. Compression peaks at 9.308 mm. The rebound reaches -2.366 mm, then settles to within 0.001 mm of neutral by 450 ms. The solver reported four redundant equations in the constrained mechanism and a maximum constraint error of 5.53e-11 or less.
- The material and force assumptions are specific to this demonstration. The travel study uses prescribed slider motion. The pulse study uses a lumped spring force, independent of the wire geometry. These checks do not establish the behavior of a real strut or the fitted car.

To recompute the force response, open a terminal in this folder and run the command below. The saved study replays the original samples even if you change pulse.json.

    solidcraft-cli run pulse.json --in spring_lab.scasm --results --json-out pulse_result.json
