# youtube-bars

Code and texts for the kids' YouTube channel **Barsy & Friends** (@BarsyKidsTV).

| Folder | What is in it |
|---|---|
| `barsy-kids-videos/` | The video skill: Python + Pillow + numpy + ffmpeg cartoons (long 16:9 story cartoons and 9:16 game Shorts), kits (`examples/*_kit.py`), story scripts, songs, fonts and voice assets, `SKILL.md`, `references/` (catalog, cast) |
| `channel/youtube_texts.txt` | Ready-to-paste YouTube titles, descriptions and tags for every video, by date |
| `channel/upload/` | `yt_upload.py` (uploads queued videos in order; the OAuth token is added by the network proxy, never stored here) and `uploaded.json` (video IDs already on the channel) |
| `tools/` | Preview / check helpers used before a full render (frame grids, overlap check, quiz check, frame sweep, cover grids, Shorts preview) |

Rendered videos, thumbnails and audio are build output and are not stored in the repository.

Render a video: `cd barsy-kids-videos/examples && python3 <script>.py OUT_DIR full`
