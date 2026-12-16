# Kestrel · Tangency Motors

[![Silver Kestrel electric fastback in a mountain valley](docs/assets/kestrel_github.jpg)](https://bherbruck.github.io/kestrel/)

**[Explore the interactive car](https://bherbruck.github.io/kestrel/) · [Download the SolidCraft model](https://bherbruck.github.io/kestrel/kestrel_cad.zip) · [Watch the films](https://bherbruck.github.io/kestrel/#films)**

Kestrel is a four-door electric fastback concept developed with Codex and SolidCraft. The project follows the car from a bare floor and two drive units to a working CAD assembly with steering, articulated suspension, four doors, a front luggage lid and a liftback.

## Open the car

The [35.5 MB design package](https://bherbruck.github.io/kestrel/kestrel_cad.zip) contains the final linked models and all 51 part files. Extract the whole archive and keep the `components` directory alongside the assemblies.

| Open in SolidCraft | What to explore |
| --- | --- |
| `kestrel_gt_motors.scasm` | The 136-joint car. Try **All open** to see the four doors, hood and liftback move together. |
| `body_motion.scasm` | The 167-joint motion variant, with steering and independent suspension travel. |
| `components/06_upright.scprt` | Step through the profiles, bearing seat and caliper interfaces in the feature history. |
| `components/02_traction_pack.scprt` | Inspect the enclosure, lid and 24 socket screws. |

The closed-position check on the packaged model reported 2,242 closed bodies and zero detected interferences. The package also includes nine sampled steering and suspension positions. These are geometry checks. The concept has not been validated for structural strength, crashworthiness or road use.

## Follow the build

- [The assembly](https://bherbruck.github.io/kestrel/assets/assembly.mp4) shows the 80-second SolidCraft build, including the battery, frame, suspension and hood emblem.
- [Neon Run](https://bherbruck.github.io/kestrel/assets/neon_run.mp4) takes Kestrel into a Blender city. The film contains flashing lights.
- [Film production](films/readme.md) includes the four release masters, lossless takes, audio, rendering scripts and verification commands.
- [Website artwork](films/web/readme.md) explains how to render the mountain scene, interactive assembly views and social preview cards.
- [Design history](history.md) and the earlier study folders preserve the iterations. Use the download above for the final linked snapshot.

## Clone with production assets

The film sources use Git LFS. To browse the code and CAD history without downloading the full film archive, skip the LFS download during clone.

~~~sh
GIT_LFS_SKIP_SMUDGE=1 git clone https://github.com/bherbruck/kestrel.git
cd kestrel
~~~

To restore the production assets later, install Git LFS and run `git lfs pull` from the repository root. The [GitHub Pages site](docs/) also works locally by opening `docs/index.html`.
