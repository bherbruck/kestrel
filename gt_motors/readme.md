# Tangency Motors | Kestrel GT

Extract the whole gt_motors folder and open kestrel_gt_motors.scasm in SolidCraft. Keep components beside both assemblies. The model uses millimetres.

## Inspect the rear windows

Open components/13_canopy.scprt and select LH Top rail or RH Top rail. The original rails now run another 128.55 mm rearward along the vehicle axis. Each 4 mm strip turns down at the corner and meets its revised Quarter seal. The strips stay with the canopy as the rear doors open. There is a nominal 0.45 mm seam to each Rear outer. The two JPGs show the left and right details under the film lighting.

## Inspect the hood

Open components/40_hood.scprt to see the five black extrusions on the hinged hood. The [SolidCraft mark](https://github.com/tangency-labs/solidcraft/blob/main/assets/styles/web/loading-logo.svg) is 96.5 mm wide, 1.65 mm thick and follows the hood plane. A 0.09 mm space allows for a bond layer. Adhesive and attachment details remain unspecified. The sheet metal hood retains three bends.

## Explore the assemblies

The main assembly has 2,185 closed bodies and 136 joints. Try the Quarter and Profile views, then the Frunk, Four doors, Liftback or All open motion studies. The companion body_motion.scasm has 167 joints. The two assemblies share 51 part files. Both resolved all 144 component links on reopening.

## Geometry checks

- The closed assembly returned zero interferences. At step 48 of All open the doors reached 56 degrees, the hood 52 and the liftback 58. The cross-occurrence check found zero interferences at this position.
- rail_fit.csv lists the closed gaps. rail_sweep.csv samples the door glass against the trim at whole degrees from 0 through 58 with the four doors moving together in a reduced closure assembly. Minimum rear glass distances were 5.79 mm to the top rails and 3.91 mm to the quarter seals.
- These checks cover nominal geometry at sampled positions. No continuous sweep, tolerance stack, sealing test, structural validation or crash analysis is implied. This concept is for design review and animation.
