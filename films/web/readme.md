# Kestrel on GitHub Pages

The complete static site is in the repository's `docs` directory. Open `docs/index.html` for an offline preview. The page contains two films, a four-stage assembly viewer, three exterior angles, portrait renders, a closure animation and the linked SolidCraft design download. The MP4s and archive in `docs` are regular files that a static host can serve directly.

## Publishing

The metadata is prepared for `https://bherbruck.github.io/kestrel/`. If the destination changes, update the canonical, Open Graph and X URLs in `docs/index.html` before deploying. Serve the contents of `docs` at the website root. The site is self-contained and can be deployed separately from the car's Git history. Publishing this directory makes the CAD ZIP and both films public.

The 1200 × 630 link card is `docs/assets/kestrel_og.jpg`. The separate 1280 × 640 repository social preview is `docs/assets/kestrel_github.jpg`. GitHub's repository preview is a separate setting from the page metadata.

## Artwork

The Blender scripts here render the lighting, terrain, car and engineering views from the production meshes. The closure sequence follows the stored All open study. The hero title uses the film's original letter outlines. The shared Space Grotesk and IBM Plex Mono font licenses are in the site assets.

For another render, use Blender 4.2 with OptiX, the film Python environment and Google Chrome on Windows. Set the BLENDER environment variable if the executable is outside the default installation path. Run from the repository root.

~~~powershell
python -m pip install -r films/requirements.txt playwright==1.66.0
python films/web/rebuild_site.py
~~~

Use `--cards-only` to skip Blender and regenerate just the identity and social cards. Review output in `films/build/web/render/site`. Copy approved assets to `docs/assets`. The script retains the existing videos, posters, licensed fonts and CAD download.

## Model snapshots

The site presents the saved Kestrel CAD package with 51 parts, 144 component links and two assemblies. The final validation reported 2,242 closed bodies, 136 joints in the main model and 167 in the motion variant. The illustrative assembly renders and films were made across development revisions. Use the downloaded model for the final feature history.
