# Kestrel GT • Front structure revision

**Open cell_frame.scasm first.** The frame has the 26 native weld features. Select Pillar detail, then turn on Inside left pillar to examine the internal webs. Cabin side looks toward the firewall. Open compare.html to switch between the earlier frame, this revision and the inside of the corner. The teal parts are the redesigned boxes.

Open **kestrel_gt_cell.scasm** to inspect the installation in the four-door fastback. The vehicle and frame assemblies reference the same structural parts. Weld annotations are maintained once in the frame assembly. Keep the components folder beside both assemblies. In the car, try the Steering sweep, Four doors, Liftback and All open motion studies.

## Geometry

The windshield base is still 380 mm ahead of the hinge pillar centerline. Each old lower upright, short horizontal tube and pair of gussets has been replaced with a closed box following the front wheel well. A 44 mm core has three pockets separated by 4 mm webs. Two 3 mm skins close each assembly to 50 mm overall width. The nominal bearing length along the sill grows from 76 to 148 mm. The windshield pillar and upper rail meet the top and front of the box. A closed reinforcement on each side connects the roof rail and windshield header.

The front bulkhead has a 1.8 mm folded panel with six bends, four vertical ribs, a shelf below the cowl and a separate steering-column reinforcement. The dashboard depth is reduced by 28 mm at its forward edge. The flat blank uses a 56 mm normal hole. The separate reinforcement has an angled 46 mm bore along the shaft. Sealing and boots are still required.

## Native files and exports

- 19_passenger_cell.scprt contains the revised tube frame. 22_pillar_boxes.scprt contains the side boxes and roof corners. 23_bulkhead.scprt contains the firewall and reinforcement details.
- weld_index.csv maps native weld numbers to body names, picked faces and illustrative leg sizes. weld_qa.json is the SolidCraft export. W1–W9 are on the left and W10–W18 are on the right. W19–W26 attach the bulkhead ribs. These 26 fillets are a selected set for design review. They do not cover all the skin seams, tube joints or body attachments. A built status confirms that SolidCraft generated the feature.
- flat_patterns/dash_panel.dxf and dash_panel.csv are the native unfolded panel and bend table. pillar_skin.dxf and roof_skin.dxf are nominal profile exports from the source sketches. They omit process and fit allowances. All dimensions are in mm.
- The stills use the exported frame with studio materials. The outboard plate is hidden in corner_open.png. The vehicle animation was exported from SolidCraft.

## Checks and limits

SolidCraft reported zero overlaps and no unchecked pairs in both the 101-body frame and 1,422-body car. checked_gaps.csv includes wheel wells, dash, shaft and key contact pairs. Minimum measured gaps were 18.66 mm from the boxes to the wheel wells, 5.37 mm from dash trim to firewall, and 9.00 mm from steering sleeve to doubler. Frame contacts are measured on coincident axis-aligned faces of the exported mesh. All frame pieces belong to a single connected group.

Motion logs cover 11 steering positions, 27 door configurations and 41 hatch and door combinations. Samples are at fixed ride height. The fits do not establish full suspension clearance, occupant protection, joint strength or fire resistance. The geometry is a design study. Material selection, core fabrication, closure seams, weld procedures, heat distortion, fatigue and crash testing are unresolved. Do not use the files as fabrication authorization.
