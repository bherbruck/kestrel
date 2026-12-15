# Kestrel films

Use the files in [masters](masters) for playback or publication. Rebuilding writes to a separate, ignored directory. The archived pictures and sound reflect the approved edits, even if the live car assembly changes later.

| Master | Runtime at 24 fps | Picture |
| --- | --- | --- |
| [Neon Run · Dead Signal](masters/kestrel_neon_run_dead_signal.mp4) | 34.5 s | 1920 × 816 |
| [Neon Run · compact](masters/kestrel_neon_run_dead_signal_compact.mp4) | 34.5 s | 1280 × 544 |
| [SolidCraft assembly loop · remixed opening](masters/solidcraft_loop_remix.mp4) | 80 s | 1920 × 1080 |
| [Blender assembly](masters/solidcraft_assembly_blender.mp4) | 77.5 s | 1920 × 1080 |

The Blender assembly is the earlier edit. The later explosion, revised upright and loop are in the SolidCraft cut. The driving film has both black emblems, the chosen first-frame thumbnail, the Black Choir score and the yellow Kestrel end card.

## Rebuild from the captured takes

Use Windows x64, Python 3.14, Git LFS and the standard Arial, Segoe UI and Consolas fonts. The native loop uses the original NVIDIA antialiasing pass. It needs a driver and CUDA 12 with NVRTC available through CUDA_PATH. The production machine used an RTX 4090 and CUDA 12.9. The other two edits can run without CUDA. The build uses ImageIO's FFmpeg binary and does not connect to a running CAD session.

Run from the repository root in PowerShell. Budget about 3.4 GiB for the films checkout, another copy in the Git LFS cache and around 15 GiB of working space for all edits. Git LFS must be able to retrieve the actual objects. A Git bundle or a copy containing only pointer files will be incomplete.

~~~powershell
git lfs install --local
git lfs pull
Set-Location films
python -m venv .venv
$python = ".\.venv\Scripts\python.exe"
& $python -m pip install -r requirements.txt
& $python build.py verify
& $python build.py rebuild all
& $python compare.py
~~~

Replace `all` with `neon`, `native` or `blender` to rebuild one edit. For example, `python compare.py neon` checks both driving exports. The comparison checks frame count, video similarity and the encoded audio stream. Encoder or library changes may affect these checks. Use the checked-in masters for the exact release bytes.

| Edit | Rebuilt files under `build/outputs/tangency_motors/` |
| --- | --- |
| neon | `neon_run_impacts/kestrel_neon_run_dead_signal*.mp4` |
| native | `assembly/loop_build/solidcraft_loop_remix.mp4` |
| blender | `assembly/solidcraft_finish/solidcraft_assembly_blender.mp4` |

## Change an edit

1. Run `python build.py prepare neon` or select another edit. This validates the inventory, copies the sources into `build/work/motor_film`, restores CAD and audio inputs, decodes the selected takes and checks every restored BGR frame against its SHA-256 digest.
2. Change the working copy under `build/work/motor_film`. Run `python build.py render neon` from the films directory to reuse those frames. Prepare and rebuild overwrite working copies. Save durable edits in `src` before preparing again.
3. Review the output and compare it to the master. When replacing a source or release, update its entry in `checksums.json`. This file hashes the assets, takes, geometry, media, inputs and masters. The hashes under `takes/*/index.json` cover decoded pixels.

### Driving cut

- `src/overdrive_edit.py` maps shots to frames and applies the grade, rain, graphic accents and end title. `src/tail_encode.py` selects the 284 replacement frames with the rear emblem and sets the opener. The last 108 frames come from the original picture-only clips in `assets/long_impacts`. To change the ending, run `python tail_encode.py --fresh-end` and then `python tail_master.py 01` from the prepared motor_film directory.
- `src/fracture.py` builds the impact from the opening beat and replaces the final 2.5 seconds of the stereo mix at frame 768. `src/tail_master.py` muxes the approved Dead Signal variant. The audio inputs include the original Black Choir track, traffic effects, stems, mixes and the isolated final impact. No generation service is needed.
- `src/night.py`, `district.py`, `pursuit.py`, `burn.py`, `hardcam.py`, `blackscene.py`, `sideslip.py` and `lateland.py` contain the procedural city, traffic, lights, vehicle animation and cameras. `wet.py` handles spray. The optional original spray pass used ModernGL 5.13.0 and glcontext 3.2.0. `tail_order.py` and `tail_pass.py` generate cropped Cycles passes for the rear emblem. `tail_composite.py` blends these into the original shots.
- For a source render, run the following from `build/work/motor_film` after preparation. This renders the underlying rear shot before applying the tail pass. The scripts use Blender 4.2 with Cycles and OptiX.

~~~powershell
& "C:\Program Files\Blender Foundation\Blender 4.2\blender.exe" -b -t 6 --python-exit-code 1 --python district.py -- 12:621
~~~

### Assembly edits and CAD replay

- In `src/sc_build`, start with `sequence.py` for part timing, `frame_film.py` for the frame and insert sequence, `clean_end.py` for the hood and outro, `final_loop.py` for the native assembly and `smooth_music.py` for the remixed score. The GPU pass uses `gpu_filter.py` and `smooth.cu`. Blender geometry and cameras are in `geometry.py`, `gallery.py`, `tube_gallery.py`, `struct_gallery.py` and the hood scripts.
- `native.py`, `recapture.py`, `take_knuckle.py` and `loop_shots.py` document how SolidCraft was driven. These are production capture scripts tied to the original app build, documents and viewport. Some operate on the active application. Use a separate session when experimenting.
- The earlier native build study is in `assets/sc_build/single_replay`. Open `kestrel_build.scasm` beside its components. For an independent CLI replay, run the following inside a disposable copy of that folder. The first command updates the hood in that copy.

~~~powershell
solidcraft-cli run hood_badge.json --in hood_blank.scprt --save components/40_hood.scprt --param-check strict
solidcraft-cli run assemble.json --save rebuilt.scasm --param-check strict
solidcraft-cli run choreography.json --in rebuilt.scasm --save rebuilt_sequence.scasm --param-check strict
~~~

The normal rebuild starts at the approved takes. It does not recapture a desktop, regenerate the music, or run a complete CAD-to-Cycles simulation. The original OBJ and MTL exports are in `geometry`. Extract each archive into the prepared motor_film directory when changing the mesh conversion. The compiled meshes, materials, component snapshots and stage metadata are already present. The lossless RGB takes contain only frames used in the edits. Unused takes, previews, temporary environments and alternate music auditions are excluded.
