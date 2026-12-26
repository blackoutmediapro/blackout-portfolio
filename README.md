# Blackout Media portfolio

Image and data repo for blackoutmedia.pro. It holds a manifest plus web-size images only. Originals stay in Lightroom and Frame.io.

## Layout

```
manifest.json        one entry per portfolio piece (the site reads this)
commercial/          Commercial and Advertising
reels/               Reel Creation
live-events/         Live Events
studio-sessions/     held for later
real-estate/         held for later
scripts/validate.py  checks the manifest and image files
```

## Add a piece

1. Export web-size images from Lightroom: long edge 2000 px, WebP or JPEG, sRGB, under 500 KB each.
2. Name them `<piece-id>-01.webp`, `<piece-id>-02.webp`, and so on, and upload them to the category folder (Add file > Upload files).
3. In `manifest.json`, set the piece's `images` to those paths (for example `"live-events/kavacon-2026-01.webp"`), fill in `role`, `scope`, `deliverables` and `value`, and change `status` from `planned` to `live`.
4. For a video, paste the public video link into `videoUrl`. Frame.io review links are not for embedding.
5. Run `python3 scripts/validate.py` if you work on a computer with the repo cloned.

## Rules

- Never commit original photos, RAW files or video files.
- Target for launch: 9 live pieces by Jan 24, 2027 (3 Commercial, 3 Reels, 3 Live Events), with no placeholders left on the site.
