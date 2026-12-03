# BIG MO portfolio

Static, data-driven portfolio. Run `python build.py` to regenerate the homepage, case-study pages, sitemap and metadata from `projects.json`.

## Adding a project

Add a confirmed entry to `projects.json` with a unique `slug`, title, category, summary, source URL, role and format. Run the build script, inspect the generated page, then commit the flat files from `publish/` and deploy. Six initial entries are portfolio sources and product projects. Selected films link to reels whose published descriptions were reviewed; contribution wording stays within those descriptions. Add client credits and outcomes only when verified.

The homepage has a 60-second vertical showreel cut from supplied commercial, property, aerial, location and AI content exports. `make_showreel.py` records source clips and in/out points. The music comes from a project audio file on the creator's workstation; confirm its licensing before wider reuse. The Vertica and listing-photo projects host optimized original exports directly, with posters cut from the corresponding videos. Other selected films use lazy-loaded Instagram embeds with a direct link as fallback. Keep vertical videos within the existing 9/16 wrapper. The Vertica case study distinguishes real foundation footage from a proposed finished view; it makes no campaign-results claim.

The CV link intentionally opens an email request until a public CV file is supplied. Availability is manually editable in `build.py`.
