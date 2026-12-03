# BIG MO portfolio

Static, data-driven portfolio. Run `python build.py` to regenerate the homepage, case-study pages, sitemap and metadata from `projects.json`.

## Adding a project

Add a confirmed entry to `projects.json` with a unique `slug`, title, category, summary, source URL, role and format. Run the build script, inspect the generated page, then commit and deploy. Six initial entries are portfolio sources and product projects. Selected films link to reels whose published descriptions were reviewed; contribution wording stays within those descriptions. Add client credits and outcomes only when verified.

Selected films use lazy-loaded Instagram embeds with a direct link as fallback. Add original video exports by hosting optimized MP4/WebM files and posters, then replacing the relevant embed with an accessible `<video controls preload="none" poster="...">` element. Keep vertical video within an aspect-ratio 9/16 wrapper. The showreel slot and Yemsays case study await original media and confirmed credits.

The CV link intentionally opens an email request until a public CV file is supplied. Availability is manually editable in `build.py`.
