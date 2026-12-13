# Kestrel GT | Faceted unibody

Keep the components folder beside all three assemblies. Start with the lower structure, then open the body and vehicle in separate SolidCraft tabs. Each assembly references the same underlying part designs for the components it shares.

- **base_frame.scasm** shows the lower structure with the pack removed. Try the Plan and Pack tabs views, Across both rockers section and Cradle separation exploded view. The 130 bodies include fasteners. The pack rails, rocker troughs and webs are native sheet features. Rectangular frame members carry the motor mounts.
- **faceted_body.scasm** shows the 471-body structure with fenders and drive cradles installed for context. The front fenders are a separate occurrence. Fixed quarters include the sails. Use the Body systems exploded view or B pillar and sill section. Weld definitions live here. The body study includes detachable parts for illustration.
- **kestrel_gt_faceted.scasm** shows the 1,752-body car. Profile shows the restored segmented roof. Try Four doors, Steering sweep, Liftback or All open. The assemblies contain 37 distinct linked part files across the project.

## Inspect the build

The same camera is used in base_view.png, floor_view.png, cell_view.png and frame_view.png. The other studio images are renders of CAD geometry. solidcraft_view.png is a direct SolidCraft model capture. The 46-second video reconstructs the development sequence from 28 saved views, including the single-peak experiment and return to the lower roof. Earlier steps were archived retrospectively. This is a milestone montage.

## What was checked

The full static SolidCraft interference runs reported no overlapping solids or unchecked pairs on any of these three configurations. The 471 body-study solids form one connected group in contact_map.csv. That map combines axis-aligned mesh face overlap with selected native clearance queries for inclined faces. A contact can be a locating surface or a small abutment. It does not establish a joint or a force capacity.

The separate clearance command could not classify two coplanar roof-bow interfaces. For both, measured body bounds meet at Z = 1318 mm, the mesh has coincident planar area, and the full interference run passed. The interface CSV identifies those two cross-checks. The battery lid has 6.5 mm to the floor and its fasteners have 2 mm. Headrest-to-structure checks are packaging distances only. No occupant model was evaluated.

Motion CSVs cover 11 steering positions, 27 door configurations and 41 hatch and door combinations, all at fixed ride height. They sample motion and skip pairs within rigid occurrences. They do not check every intermediate state or suspension travel.

## Limits

W1 through W42 are illustrative native fillets at selected interfaces. The empty weld-length fields in the QA export are unknown. Joining schedules, fastener threads, full mounting details, closures, seals, access, tolerances, corrosion protection, materials and suspension movement still need engineering. The 46 indexed flat patterns and bend tables are nominal concept geometry. The additional pillar outline is a profile only. Some shaped members are lofts or extruded outlines with no developed blank. Do not release these files for fabrication. No structural, fatigue, rollover or crash validation has been performed.
