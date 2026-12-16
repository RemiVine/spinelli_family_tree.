# Spinelli / Spinedi family archive

Private working transcription of two overlapping genealogies by Erica Spinelli. This is not a verified civil-register genealogy. The scans include living or possibly living people, children and personal dates. Keep the whole project private unless you have consent and have prepared a separate redacted public dataset. A public web page exposes its embedded data even if fields are hidden visually.

## Open and navigate

Open `index.html` in a browser. No installation or internet is necessary for the tree. Click a person to see their record; use +/− to expand branches. Click Francesco (1792) to start at him, or Earliest ancestor for the historic line. Search, People, To verify, Places and Sources are available. The Places tab links to OpenStreetMap searches; it does not yet plot birth markers. The original scan links work with the included `sources` folder.

## Edit and rebuild

- `family.json` is the authoritative editable dataset. Do not edit the embedded data in `index.html` manually.
- `template.html` is the website layout and behavior.
- `build.py` validates person IDs, parent and partner references, date formats, duplicate partner pairs, and parent cycles, then builds a standalone `index.html`.
- `sources/` contains the original scans; `photos/` is reserved for images.

Install Python 3 if necessary. In a terminal opened in this folder run `python build.py` after saving edits to `family.json`. In Windows use `py build.py` if `python` is not recognized. No additional Python packages are needed. Reopen or refresh `index.html`.

### Add a person

Append an object to the `people` list in `family.json`, separated by commas as required by JSON. Give every person a new stable ID (do not reuse names as unique keys). Example with invented values, not family history:

```json
{
  "id": "example_child_01",
  "name": "Example Child",
  "birth": "2000-01-01",
  "death": "",
  "parents": ["existing_parent_id_1", "existing_parent_id_2"],
  "notes": "",
  "review": "",
  "sources": [],
  "photo": "photos/example_child_01.jpg",
  "events": [],
  "birth_place": "",
  "death_place": "",
  "occupation": ""
}
```

Replace example parent IDs with real IDs from the file or leave `parents` empty if unknown. Dates are `YYYY-MM-DD` or `YYYY` for known years only; use empty strings when unknown. Names remain as transcribed where surnames were not written. Add a review note for ambiguities and keep scan source references. For a spouse or partner, first add their person record, then add a separate union record in `unions`:

```json
{
  "partners": ["existing_person_id", "new_partner_id"],
  "date": "",
  "status": "married",
  "place": "",
  "review": "",
  "sources": []
}
```

Use `separated` or `partner / unspecified` where appropriate. A separation is not necessarily a divorce. Children are linked via their own `parents` array, so remarriage does not require changing existing parent records. Add source descriptions to the top-level `sources` dictionary as needed (the current Sources tab has scan links for A and B; extend it when adding additional files). The current data supports one union per pair; if the same two people marry twice, extend the schema or record the second event in a note.

### Photos and places

Save photographs in `photos/` and enter a relative path in the person's `photo` field. The site currently displays one portrait per person. To add albums or document images, extend the schema with a media list and update the detail panel. Keep captions, dates, source and permissions. Add known birth and death places in the existing fields; other dated locations go in `events`, e.g. `{"type":"Residence","date":"1834","place":"Ticino","note":"Returned to the region"}`. For a future map, store verified latitude/longitude for each location and event type; then render markers with a library such as Leaflet. Never infer birthplace from residence or a marriage annotation.

### GitHub

For private version history, create a private repository and commit the project files. Use `index.html` locally or share the ZIP securely. For public hosting, create a separate consented/redacted dataset and remove the private source images, photographs and private JSON from that repository entirely. Rebuild the public HTML using only public data. A static website has no built-in authentication. Do not assume a private repository automatically makes its published website private.

### Review priorities

- Earliest Alessandro-to-Domenico connection has a question mark in A.
- Spinedi/Spinelli spellings are retained, not treated as distinct families.
- Shared portion is merged by identity (Donato Pietro, Domenico Maria, Francesco, siblings and spouses); two unnamed twins are separate people.
- Donato Domenico in Giuseppe's red-note branch has conflicting birth years (1776/1778); no year chosen.
- Domenico Maria and Liberata Domenica have ambiguous month readings. Some dates elsewhere remain tentative, particularly small handwriting and far-right modern branch.
- Red notes contain additional descendant surnames and people; not all can be reliably assigned to parents. They are partially captured as notes; compare original scans before adding the rest.
- Several modern partners/child links are inferred from layout, flagged where especially unclear. All transcription should be checked by a family member. No external records or locations have been verified.
