# Kestrel AWD  /  SolidCraft 0.63

![Kestrel AWD from the front](showcase/kestrel_front.png)

**Open kestrel_awd.scasm first.** Keep the components folder beside the assembly. It contains 19 linked source designs plus a separate damper sleeve detail. The car is a four-seat, four-door electric fastback concept for CAD review. All model lengths are in millimetres.

## Three ways to present the model

| Open | Try | What to watch |
|---|---|---|
| [kestrel_awd.scasm](kestrel_awd.scasm) | Start in Reveal, switch to Profile, then pair the Systems exploded view with Exploded overview. | The canopy lifts clear, the body and cabin separate, and the pack drops below the frame. Exploded positions are illustrations, not disassembly paths. |
| [chassis_awd.scasm](chassis_awd.scasm) | Choose Steering inspection and play Steering sweep. Use Wheel service to separate the wheels. | The handwheel drives the pinion, rack, two track rods and front carriers. The inside wheel turns farther. Use Open pack to look through the lid. |
| [suspension_lab.scasm](suspension_lab.scasm) | Play Compression or change the bump parameter from −40 to +30 mm, returning to 0 afterwards. | A 91-body demonstrator rebuilds the spring, damper, arms, upright and wheel together. It has a relieved carrier and spherical pads specific to this rig. |

The main assembly also has four saved sections. **Driver section** cuts at Y = −390 through the driver. Use the reverse side to see the open cabin from the left. **Axle section** crosses the front axle at X = −1200. **Motor section** and **Battery section** cut at Z = 330 and 247. Switch the section off before showing the exploded view.

[Steering replay](showcase/steering_sweep.gif) · [Compression replay](showcase/compression.gif) · [Exploded replay](showcase/exploded_view.gif) · [Driver section](showcase/driver_section.png)

![Exposed platform](showcase/kestrel_platform.png)

## Geometry and checks

| Test | Result |
|---|---|
| Reopened master | 1,210 closed solid bodies, 11,263 faces, 29 external component placements and three internal component groups. The 29 links resolved with no changed sources. Bodies include hardware and repeated features. |
| Package | 4,559 long × 1,990 wide across the arch trim, 2,396 across the mirrors, 1,451 high. Wheelbase 2,800 and wheel track 1,690. Front overhang 921, rear 838. |
| Front geometry | The glass begins 83 behind the axle. The hood starts at a nominal 748 before the folded return. Front arch trim tops out at 735. Wheel well and tire tops are 703 and 660 at rest. This gives 43 of vertical clearance at the crown, not a full travel envelope. |
| Structure and power | Two 2,000 × 74 × 140 main rails with 3 mm nominal walls. Two transverse drive packages with rotor, stator, windings, 18/54 gear pairs, inverter and halfshafts. Twelve pack modules × twelve modeled prismatic cells. No capacity, range or power claim. |
| Static interference | 1,210 bodies checked, 3,384 candidate pairs, 0 overlaps, 0 unchecked, 0 excluded. The full check took 7.33 s on this machine. |
| Steering | 18 joints plus three motion links. All 11 sampled poses from −250° to +250° at 50° intervals had zero joint conflicts and zero overlaps or unchecked pairs between occurrences. All four roll joints moved 30° and returned. |
| Steering ratio | Wheel and driver cushion centers share Y = −390. At 250° input, 130° at the pinion gives 45.379 mm of travel at 20 mm pitch radius. The front angles are 18.902° and 16.894°. The ratio to their mean is 13.97 to 1 at lock. |
| Suspension rig | At −40, −20, 0, +15 and +30, tire top moved from 620 to 690. Spring vertical span fell from 273.99 to 246.72. Every pose passed the internal interference check. This study is independent of the car’s steering. |
| Performance | The saved 98-command master script took 3.22 s inside SolidCraft to place prebuilt parts, create joints and views, and measure. The 11-position steering check took 9.87 s. Single runs exclude source part creation and are not viewport frame rates. |

[Instance list](checks/instances.csv) · [Body extents](checks/solids.csv) · [Steering samples](checks/steering.csv) · [Suspension samples](checks/compression.csv) · [Static check](checks/static_result.json)

## Fabrication review

Six sheet-metal profiles have [flat DXFs and bend tables](flat_patterns). The assumed development rule uses 1.8 mm stock, 4 mm inside radius and K = 0.42. A fabricator must confirm stock, bend allowance, springback, reliefs, tool access, sequence and machine capacity. The DXFs include bend lines and notes on separate layers. **Do not send them directly to a cutter.** The remaining exterior comprises flat panels and trim without a complete joint or attachment design.

| Panel | Developed blank, mm | Bends |
|---|---:|---:|
| Hood | 1714 × 953.76 | 3 |
| Trunk | 1714 × 282.94 | 2 |
| Nose return | 1724 × 381.93 | 3 |
| Rear closure | 1940 × 759.52 | 2 |
| Valance | 1726 × 236.28 | 1 |
| Rocker, two placements | 1898 × 212.76 | 2 |

[Damper sleeve drawing](components/16_damper_bush.scdwg) and [source](components/16_damper_bush.scprt) give one example of a part taken out for detailing. The sleeve is 26 long, 36 OD and 14.4 ID for the modeled 14 pin. It is an independent nominal detail. The drawing template’s default mass and tolerance text have no release authority. Material, fit, finish and retention are open.

**This is a packaging and motion model, not a fabrication release.** Some parts have only positional relationships. Fasteners, bearing and pivot retention, welds, body mounts, glazing seals, door hinges, latches and load paths remain incomplete. The steering reduction and CV articulation are idealized. Wheel roll is independent of motor rotor motion. The motors, battery, brakes, electrical protection, cooling circuits and wiring are incomplete functional representations. The car has no coupled bump-and-steer, tire deformation, strength, fatigue, thermal, crash or road validation. Default densities make vehicle mass unreliable. The $50k positioning is a styling target with no cost estimate.

## Styling references

The front / wheelbase / rear split is 20.2% / 61.4% / 18.4%. The forward glass and short rear deck are deliberate. Tesla’s published dimensions below are reference values, not a specification for Kestrel. The [new Roadster gallery](https://www.caranddriver.com/photos/a74152579/tesla-roadster-revealed-exterior-gallery/) informed the low light bar and wedge. No verified overhangs for that prototype were used.

| Reference | Front | Wheelbase | Rear |
|---|---:|---:|---:|
| [Model 3](https://www.tesla.com/ownersmanual/model3/en_us/GUID-56562137-FC31-4110-A13C-9A9FC6657BF0.html) | 868 | 2875 | 977 |
| [Model S](https://www.tesla.com/ownersmanual/models/en_us/GUID-91E5877F-3CD2-4B3B-B2B8-B5DB4A6C0A05.html) | 961 | 2960 | 1100 |
| [Model X](https://www.tesla.com/ownersmanual/modelx/en_us/GUID-91E5877F-3CD2-4B3B-B2B8-B5DB4A6C0A05.html) | 988 | 2965 | 1104 |
| [Model Y](https://www.tesla.com/ownersmanual/modely/en_us/GUID-1E76B638-7B12-4D9A-8767-94B7F1E92A0E.html) | 893 | 2890 | 1011 |
| [Cybertruck](https://www.tesla.com/ownersmanual/cybertruck/en_us/GUID-12A976DD-EB60-431B-AFF1-5A37E95006DB.html) | 878.3 | 3635 | 1169.6 |

## Visuals

[Front](showcase/kestrel_front.png) · [Rear](showcase/kestrel_rear.png) · [Exploded](showcase/kestrel_exploded.png) · [Platform](showcase/kestrel_platform.png)

Studio images use the exported SolidCraft geometry with Blender lighting and materials. The platform and exploded images hide the pack cover and its fixings to expose the cells. Separation distances in the studio image are set for visibility. The GIFs and section preview were rendered by SolidCraft.
