# Kestrel GT | Hexagonal wheel arches

Open kestrel_gt_hexagon.scasm for the complete dual-motor sedan. Open hexagon_body.scasm for the body with 42 selected fillet welds or base_frame.scasm for the lower structure. Keep components alongside all three assemblies. The two angular versions share tire size, track, axle centers and the tapered body proportions with gt_taper.

## Design changes

- 31_fenders and 30_quarters use open-bottom profiles with straight legs, sloped shoulders, horizontal crowns and 18 mm lips. The front and rear openings have half-widths of 393 and 385 mm. The 680 mm tires have nominal gaps of 53 mm and 45 mm to the visible crowns at rest. The barrel OD is 508 mm.
- 21_upper_rails contains four folded inner tubs using the nominal 1.8 mm sheet rule with a 4 mm bend radius and K factor 0.42. Each tub has four bends. At the front, the hidden bend lines were lowered and the crown dropped by 8 mm to clear the pillar cores. Use the actual angles from the tables for these parts. See flat_patterns for left and right front and rear wheel_tub DXFs and CSVs. There are 50 native sheet blanks with 149 bends across this study. sheet_index.csv lists the sources. Solid profiles and lofts may lack developed blanks.
- The assembly is for concept review. Check material, bend allowances, brake access, flange sequence, attachment details and tolerance stack before cutting. The weld set is partial. Structural strength, rollover and crash performance are unvalidated.

## Checks

- Full vehicle, 1,732 closed bodies. Body assembly, 451. Lower structure, 130. These views reuse components. Full car and body static interference tests returned zero overlaps and zero unchecked pairs.
- Across 21 column positions from -250 to +250 degrees the smallest measured front tire clearance was 14.74 mm. See tire_clearance.csv for the 168 measurements to front tubs, aprons, wings and lips. The front tub to pillar core gap was 4.74 mm at rest.
- Separate checks cover 11 steering, 27 door and 41 hatch and door configurations. Motion tests omit comparisons within rigid occurrences. No combined suspension travel and steering sweep, tire deformation or continuous motion check has been completed.
- All 42 selected native fillet welds reported built on reopening the body study. The body contact map covers 451 bodies. Two head bows were indeterminate in pairwise clearance and checked separately against the roof inner by coincident mesh contacts and matching bounds at Z = 1318 mm. See interface_checks.csv and solidcraft_ai_notes.md. Contact alone does not establish a structural connection.
