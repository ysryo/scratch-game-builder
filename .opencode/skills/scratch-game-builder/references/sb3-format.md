# Scratch 3 `.sb3` Package Format

## Container

An `.sb3` project is a ZIP archive. The archive normally contains:

- `project.json` at the archive root.
- Costume and sound assets referenced by the JSON.
- Optional additional project assets.

Do not place `project.json` inside an extra enclosing folder.

## Top-level project JSON

A typical project has this general shape:

```json
{
  "targets": [],
  "monitors": [],
  "extensions": [],
  "meta": {
    "semver": "3.0.0",
    "vm": "0.2.0",
    "agent": "OpenCode Scratch Game Builder"
  }
}
```

Use actual target data; the empty arrays above are only a shape illustration.

## Targets

The stage target and sprite targets contain fields such as:

- `isStage`
- `name`
- `variables`
- `lists`
- `broadcasts`
- `blocks`
- `comments`
- `currentCostume`
- `costumes`
- `sounds`
- `volume`
- `layerOrder`

Sprite targets also commonly include position, size, direction, visibility, and rotation-style properties.

## Asset naming

For an asset's bytes:

1. Compute the lowercase hexadecimal MD5 digest.
2. Use a filename such as `<md5>.svg`, `<md5>.png`, or `<md5>.wav`.
3. Set the corresponding `md5ext` field to that filename.
4. Set `assetId` to the digest portion.
5. Set `dataFormat` to the extension without the dot.
6. Include the file in the root of the `.sb3` ZIP.

Costume records also need a name and rotation center. Sound records need a name and appropriate format metadata.

## Important

Scratch's exact accepted JSON fields and block input encodings are best verified using a project saved by Scratch 3 itself. Treat this document as a package overview, not a substitute for a known-good project fixture or runtime testing.
