# Kestrel GT | Active suspension

Open kestrel_gt_seams.scasm for the complete car. The body is the fixed reference, so the four wheels move relative to the body. Open active_chassis.scasm to see the rolling platform without the exterior. Use active_corner.scasm for the left front suspension with the wheel removed and its steering held straight during playback.

The additional Steer and bump study in active_corner.scasm cycles the carrier through ±16 degrees of steer with the spring connected. The main vehicle uses rack actuation. See upright.md for the bearing, stud, steering arm and rear toe details.

## Playback

Open the motion studies in SolidCraft and scrub any of these studies. All start and end at the nominal pose.

| Study | Steps | What to look for |
| --- | --- | --- |
| Spring travel | 0 to 80 | Corner model only. Bump at 20, rebound at 60. |
| Four corners | 0 to 144 | Bump then rebound at each wheel separately. FL at 12 and 24, FR at 48 and 60, RL at 84 and 96, RR at 120 and 132. |
| Cross articulation | 0 to 80 | Opposite diagonals move together. Extreme poses at 20 and 60. |
| Heave | 0 to 80 | Four wheels in compression at 20 and rebound at 60. |
| Turn and compress | 0 to 96 | Cross articulation at +220 and -220 degrees of steering input. |
| Steering sweep | 0 to 80 | Column turns to each 250 degree limit at fixed height. |

The last five studies are in both the car and platform. For manual adjustment, drive FL bump, FR bump, RL bump or RR bump in degrees. Positive rotates that wheel upwards. The angular range is -7.5 to +7 degrees, giving approximately 34.46 mm droop and 32.17 mm bump from the nominal pose. Drive Column for steering. When only one member of the front loop is driven, the solver can move an unkeyed input as it closes the steering linkage. Use the studies to specify all four arm angles and the steering column at once. Playing step 0 resets those five inputs.

## Geometry and kinematics

- Two equal 264 mm arms form a parallel four-bar at each corner. The projected vertical travel is 264 times the sine of the lower arm angle. A separate kingpin axis provides front steering. Each parallel rear toe link holds nominal toe through travel.
- The lower arm carries a damper eye 102 mm outboard and 45 mm above its pivot axis. The top eye is 382 mm above the bottom eye at rest. Two revolute joints and a coaxial slider close the strut loop. Full bump shortens the strut by 12.04 mm. Full rebound lengthens it by 13.73 mm.
- Each spring uses 16 linked half turns with 13 mm wire and nominal 84 mm centerline diameter. Fifteen motion links distribute rotation about the alternating hinge axes. The top and bottom hinges close the chain at the spring seats. The geometry changes with actual slider extension. These are kinematic proxies for an elastic spring. The virtual cuts are not a manufacturing specification.
- Four ball joints let the front steering links pitch as each wheel moves. The outboard CV centers and parallel arm pivots are on matching axes. Each axle shaft follows the lower arm at a 1 to 1 angular ratio. Gear and wheel rotation, CV internals, drivetrain torque and axle plunge are outside this motion study.
- The joints model displacement. No gravity settle, tire model, spring force, damping force, suspension tuning, contact response, stress or durability result is implied. All reported clearances are sampled at nominal dimensions. The modeled range is a demonstration envelope.

## Native design files

The linked components include separate tower, upper and lower arm, ball stud, telescoping damper, spring segment, halfshaft, rack and steering link designs. Both front and rear drive units use the same 04_edrive.scprt in opposite orientations. Keep the components directory beside the assemblies.


## Fit checks

The suspension_check.csv file contains 29 sampled states including neutral returns and repeated checkpoints. In this file, Limit audit is a temporary test sequence combining both steering locks with neutral, collective compression and collective rebound. The remaining rows use the named studies stored in the car.

All 2,180 bodies were included in the initial full static interference check. Subsequent samples omit internal pairs within rigid occurrences. No overlaps, unclassified pairs, joint conflicts or joint errors were reported in these checks. Wheel rise, strut travel and first spring hinge rotation were compared to their analytic relationships using actual joint values.

The suspension_clearance.csv file contains 464 exact distances for the four tires to each corresponding wheel tub, apron, wing and arch. The smallest front tire gap was 4.935 mm to the front tub at full bump and full steering lock. At ride height and the same steering lock the minimum was 17.090 mm. The Turn and compress demonstration leaves 11.492 mm at its tightest measured keyframe. The smallest rear tire gap was 16.826 mm. The 4.935 mm margin needs further work before physical use, especially for tire compliance and manufacturing tolerances. These samples do not certify clearance through a continuous sweep.
