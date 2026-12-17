<p align="center">
  <a href="https://solidcraft.io/"><img src="docs/assets/made_with_solidcraft.svg" width="228" height="52" alt="Made with SolidCraft" /></a>
</p>

<h1 align="center">Kestrel · Tangency Motors</h1>

<p align="center">
  <a href="https://bherbruck.github.io/kestrel/">Explore the interactive car</a> ·
  <a href="https://app.solidcraft.io/?open=https%3A%2F%2Fbherbruck.github.io%2Fkestrel%2Fkestrel.sc">Open in SolidCraft</a> ·
  <a href="https://bherbruck.github.io/kestrel/kestrel_cad.zip">Download the source ZIP</a> ·
  <a href="https://bherbruck.github.io/kestrel/#films">Watch the films</a>
</p>

<p align="center">
  <a href="https://bherbruck.github.io/kestrel/"><img src="docs/assets/kestrel_github.jpg" alt="Kestrel on a neon-lit city street" /></a>
</p>

Kestrel is a four-door electric fastback concept developed with Codex and SolidCraft. The project follows the car from a bare floor and two drive units to a working CAD assembly with steering, articulated suspension, four doors, a front luggage lid and a liftback.

## Open the car

[Open Kestrel in your browser](https://app.solidcraft.io/?open=https%3A%2F%2Fbherbruck.github.io%2Fkestrel%2Fkestrel.sc) or download the [standalone SolidCraft file](https://bherbruck.github.io/kestrel/kestrel.sc) (5.95 MB). The single file contains the model geometry, 136 joints, nine motion studies and 21 named views. It opens without external part files. The browser generates the display meshes progressively.

### Linked source files

The [35.2 MB design package](https://bherbruck.github.io/kestrel/kestrel_cad.zip) contains the final linked models and all 51 part files. Extract the whole archive and keep the `components` directory alongside the assemblies.

| Open in SolidCraft | What to explore |
| --- | --- |
| `kestrel_gt_motors.scasm` | The 136-joint car. Try **All open** to see the four doors, hood and liftback move together. |
| `body_motion.scasm` | The 167-joint motion variant, with steering and independent suspension travel. |
| `components/06_upright.scprt` | Step through the profiles, bearing seat and caliper interfaces in the feature history. |
| `components/02_traction_pack.scprt` | Inspect the enclosure, lid and 24 socket screws. |

The closed-position check on the packaged model reported 2,242 closed bodies and zero detected interferences. The package also includes nine sampled steering and suspension positions. These are geometry checks. The concept has not been validated for structural strength, crashworthiness or road use.

## Watch the build

- [SolidCraft assembly film](https://bherbruck.github.io/kestrel/assets/assembly.mp4) follows the battery, frame, suspension and hood emblem over 80 seconds.
- [Neon Run](https://bherbruck.github.io/kestrel/assets/neon_run.mp4) takes Kestrel into a Blender city. The film contains flashing lights.

## Work with the model

Clone the repository and open [gt_motors/kestrel_gt_motors.scasm](gt_motors/kestrel_gt_motors.scasm) in SolidCraft. Keep the [components](gt_motors/components) directory beside it. The [model guide](gt_motors/readme.md) describes the moving parts and the included clearance checks.

~~~sh
git clone https://github.com/bherbruck/kestrel.git
~~~

The clone contains the current CAD, the website source and two silent web previews. The 1.8 MB Neon Run loop opens the site. Scrolling through Engineering moves one continuous 4.1 MB assembly sequence forward or backward. Each stage holds briefly at its completed position. The chapter buttons scroll to those same positions. With reduced motion enabled, the buttons switch between still renders. The standalone model and [finished films](https://github.com/bherbruck/kestrel/releases/tag/v1.0) live in GitHub Releases. GitHub Pages packages the model and adds the standalone file and both films at deploy time. No Git LFS setup is required.

<details>
<summary>Use the Made with SolidCraft badge in your README</summary>

Copy this block to center the badge and link it to SolidCraft.

~~~html
<p align="center">
  <a href="https://solidcraft.io/"><img src="https://bherbruck.github.io/kestrel/assets/made_with_solidcraft.svg" width="228" height="52" alt="Made with SolidCraft" /></a>
</p>
~~~

For an inline badge, use Markdown.

~~~markdown
[![Made with SolidCraft](https://bherbruck.github.io/kestrel/assets/made_with_solidcraft.svg)](https://solidcraft.io/)
~~~

You can also [save the self-contained SVG](docs/assets/made_with_solidcraft.svg) in your own repository and use a relative image path.

</details>
