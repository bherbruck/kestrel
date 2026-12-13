# Kestrel GT Fastback AWD

Open **kestrel_gt_fastback.scasm** with the components folder beside it. The four-seat assembly uses 26 linked part files. **body_frame.scasm** opens the bare structure and shares the same three frame files.

## What to try

- Choose **Rear** for the closed silhouette. Switch to **Liftback** for more space above the car and play **All open** to move the four doors and liftgate. **Liftback** also names the hatch-only study. Drive the **Liftgate** revolute joint between 0 and 52 degrees to position it independently. The highest point reaches about 2,215 mm at full opening.
- Play **Four doors** to move the doors separately from the hatch, or **Steering sweep** for the rack and pinion. Each door has its own hinge joint with 58 degrees of travel.
- Open **compare.html** for an aligned view of the GT sedan and the fastback. The windshield starts 105 mm farther forward, 12 mm ahead of the front axle. The leading edge of the hood stays at 730 mm. The minimum vertical band above the front arch trim is about 90 mm. The rear glass and lower panel form a single 16.8 degree slope and lift together.
- Use **Driver section** to inspect the continuous cargo space behind the rear seats. The floor steps down from 737 to 582 mm above ground behind the motor. The rear structural tie now passes below the load floor. The rear seats are fixed.

## Frame

The 22-piece lower platform and 39-piece passenger cell connect to 29 additional frame pieces in **21_upper_rails.scprt**. The front upper tubes run from the cowl above the front wheel wells to the nose tie. The rear tubes follow the quarters to the tail. The upper structure has four suspension cap connections and risers to the lower transverse beams. Orange highlights the upper and side structure, silver the lower chassis, and blue the bumper supports in the frame preview.

The 90 pieces form one connected set through 120 planar face contacts in the exported frame mesh. The contact CSV records axis-aligned face intersections above 0.5 square millimetres with plane offsets rounded to 0.001 mm. All four cap feet meet the corresponding cap height at 691 mm with overlapping footprints. These checks establish geometric alignment only.

## Verification and limits

SolidCraft returned 1,411 closed bodies and zero overlaps or unchecked pairs in the static check of 3,853 candidate pairs. The three CSV motion logs cover 41 liftgate and door combinations, 27 door configurations and 11 steering positions. These are samples at fixed ride height. They do not cover every intermediate pose, suspension movement or deformation.

This is a packaging and kinematics concept. It still needs hinge retention, lift assistance, a latch, bonding and seal details, drainage, welds, attachment design, occupant checks and structural testing. No crash, rollover or road performance is established. The six DXFs and bend tables are for design review. The animation is a SolidCraft motion export. Blender supplied lighting and finishes for the still images of the CAD geometry.
