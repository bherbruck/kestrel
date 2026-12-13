# Kestrel GT Sedan AWD

Open **kestrel_gt_sedan.scasm** with the components folder beside it. The assembly uses 24 source parts, including four individual door files. The two rows seat four. The body has a nominal 1,380 mm roof height on a 2,800 mm wheelbase and a fixed rear window ahead of a separate trunk panel.

Open **body_frame.scasm** for the bare structure. Both assemblies use the same linked frame parts. In frame_view.png, the passenger cell is orange, the lower platform is silver and the bumper support tubes are blue. The colors identify components only.

## Proportions

Open **compare.html** to slide between the two sedan bodies at matched scale. The new body spans 4,843 mm overall. Front and rear overhangs are approximately 1,045 and 998 mm. The hood leading edge rose from 620 to 730 mm and the rear deck edge from 796 to 901 mm. The rear deck angle dropped from 12.7 to 5.3 degrees.

The narrowest exposed vertical strip of side panel above the front arch trim grew from 21.5 to 84.4 mm. Above the rear arch it grew from 109.6 to 169.6 mm. These are profile dimensions between trim and shoulder fold. Tire travel clearance remains a separate question.

## Explore in SolidCraft

- Play **Four doors** to open all four doors together to 56 degrees and close them. Each door carries its own glass, trim, beam and handle. Drive any individual door hinge between 0 and 58 degrees. FL and FR refer to the front doors. RL and RR are the rear doors.
- Play **Steering sweep** to exercise the column, rack and front wheels.
- Use **Profile** or **Rear** to inspect the roofline. Use **Driver section** to see both rows. Try **Systems** in the **Exploded overview** view to separate major assemblies.

## Fit checks

The closed model has 1,352 closed solid bodies. The full check returned no overlaps and no unchecked pairs among 3,680 candidates. The CSV files record additional checks between components for 27 door positions and 11 steering positions. These are discrete samples at fixed ride height. Suspension travel and combinations of simultaneous door and steering motion were outside this check.

## Structure and remaining engineering

The lower platform uses 22 bodies. The 35 passenger-cell bodies include hollow sills and floor bearers, three pairs of two-part pillars, upper side rails, windshield and backlight headers, a central roof bow, side supports, reinforcing plates and transverse ties. The longer bumper supports are hollow sections. No collapse behavior has been established.

The frame mesh check found one connected set with 82 pairs of nominally touching faces. **frame_contacts.csv** lists the common area of planar end or side faces in the exported geometry, using axis-aligned planes rounded to 0.001 mm and an area cutoff of 0.5 square millimetres. Contact areas give no information about welds, load capacity or attachment strength. Profiles and gauges are provisional.

The seat cushion tops are 56 mm lower. The top of the upholstery is at 474 mm and the underside of the central roof bow is at 1,268 mm. This 794 mm difference in elevation is only a packaging reference. Check seated head and knee envelopes, eye position and belt anchor geometry with occupant models before freezing the roof and floor.

No rollover, crash, occupant injury or battery intrusion performance is claimed. Next engineering work includes specifying alloys and joints, defining restraint and battery mounts, establishing vehicle mass, checking pillar buckling and deformation with nonlinear analysis, and physically testing the resulting design. [NHTSA's roof crush procedure](https://www.nhtsa.gov/sites/nhtsa.gov/files/2023-06/TP-216a-01.pdf) provides a reference for the physical test.

This CAD concept still needs occupant and access studies, door retention, latches, glass mechanisms, seals, attachment details, tolerance analysis and structural validation. The six sheet-metal patterns and bend tables are for design review only. The exterior PNGs use Blender studio materials on the exported geometry. The GIF was exported directly from the SolidCraft motion study.
