# Hologram greeting card

Version 1.0 - 2026-12-27

A phone web page that shows you as a small hologram. People scan a QR code, see you, hear a short greeting in your own voice and pick what to do next. It is made for a job search, a meetup or a calling card.

It is one HTML file. It needs no build step, no library and no account. Any static host with https can serve it.

## What a visitor can do
- **Tap to hear me:** your real voice over a talking clip of you.
- **Save contact:** adds you to their phone contacts.
- **LinkedIn**, **My website**, **See my CV**, **Watch my video:** one tap each. Leave a value empty and its button hides (website and video).
- **Put me on your desk:** the phone camera opens and the hologram stands on their desk. They drag it, size it and lock it in place.

## Try it in two minutes
1. Run the preview server:
   ```
   python preview_server.py
   ```
2. Open http://localhost:8766 in a browser.
3. You see a stand-in figure. Every button works. The page uses the stand-in until your own videos are in `media/`.

Use this server, not `python -m http.server`. Python's plain server cannot jump inside a video, so clips freeze instead of repeating.

## Make it yours
Follow [docs/BUILD_GUIDE.md](docs/BUILD_GUIDE.md). In short:

| You make | With | It becomes |
|---|---|---|
| One full-body picture on a plain light wall | An image model, from your real photos | The first frame of both clips |
| An 8-second idle clip | An image-to-video model | `media/idle.mp4` |
| An 8-second talking clip | The same model | `media/talk.mp4` |
| A voice recording of the greeting | Your phone | `media/greeting.m4a` |
| Your details | A text editor | The `CARD` block at the top of `index.html`, and `contact.vcf` |

The prompts for the picture and the clips are in [docs/PROMPTS.md](docs/PROMPTS.md).

## Folder map
| Path | Holds |
|---|---|
| `index.html` | The whole card. Everything you edit is in the `CARD` block at the top of the script. |
| `contact.example.vcf` | Copy it to `contact.vcf` and fill it in. "Save contact" opens it. |
| `media/` | Your clips, voice, CV and video. Git ignores it. |
| `preview_server.py` | Local preview at http://localhost:8766. Do not publish it. |
| `tools/build_site.py` | Builds the clean `site/` folder to upload. |
| `tools/make_qr.py` | Makes the QR code from your final link. |
| `docs/BUILD_GUIDE.md` | The steps, from the first photo to the printed QR code. |
| `docs/PROMPTS.md` | Prompts for the picture and clips, and prompts for an AI coding agent. |
| `docs/LESSONS.md` | What went wrong while this was built, and the fix for each. |
| `CLAUDE.md`, `AGENTS.md` | Rules for an AI agent that works on your card. |
| `skill/hologram-card-builder/` | A skill that teaches an agent the whole process. |

## How it works
- **Wall removal.** The page reads each video frame on a 144 x 256 grid. It reads the wall colour at the left and right edge of every row and blends it across the row, so an unevenly lit wall still drops out. A wall-coloured cell counts as background only when it connects to the frame edge. A white shirt inside a dark jacket therefore stays. Warm (skin) colours always stay. `keyThreshold` sets how strict it is.
- **The hologram look.** What is left is drawn as tinted dots. Bright parts of the video are solid and dark parts are see-through. A bright line follows the outline. A beam, a ring platform, floating dust and a small flicker finish it.
- **The greeting.** The talking clip is always silent. Your recording is the clock. The clip waits on its first frame until the voice starts, then the page keeps the clip on the voice: it plays a little faster or slower for small gaps and jumps for gaps over 0.3 seconds. The page fetches the voice and the clip in the background, so the first tap starts both at once.
- **Buttons that glow.** `lightUp` in the `CARD` block lists which button glows while your voice names it, in seconds of the recording.
- **The desk view.** The back camera plays behind the hologram. After "Lock me here" the hologram follows the phone's motion sensor, so it stays on its spot when the phone turns.

## Publish
1. Build the upload folder:
   ```
   python tools/build_site.py
   ```
2. Read the printed file list. Everything on it becomes public for anyone with the link.
3. Upload the `site/` folder to a static host that gives you an https address. The camera view only works on https.
4. Open the link on a real phone, signed out, and try every button.

By default the page asks search engines to stay away. Add `--allow-search` to change that.

## Make the QR code
Do this last, from the final link. A printed code cannot be changed.
```
python tools/make_qr.py https://your-final-link.example my-qr
```
You get `my-qr.svg` for print and `my-qr.png` for screens. Scan it with two phones before you print it.

Do not ask an image model to draw a QR code. It draws something that looks like one and does not scan.

## Privacy
Your face, voice, CV and contact details are open to anyone who has the link. Decide what goes on the card before you publish. Leave your home address and ID numbers off the CV.

`.gitignore` keeps `media/`, `contact.vcf` and `site/` out of git. Your name and links in `index.html` are not ignored. Check before you push to a public repository.

## Work on it with an AI agent
- `CLAUDE.md` holds the rules: agree the scope first, build only that, publish only with your yes.
- `docs/PROMPTS.md` has prompts you can paste for each job.
- `skill/hologram-card-builder/SKILL.md` teaches the whole process. Copy that folder into your agent's skills folder.

## Credits
The idea of a hologram business card comes from a tutorial video by Tristen O'Brien: https://www.youtube.com/watch?v=RG8zh7PFlyc. The code in this folder was written from scratch.

## License
No license file is included yet. Add one before you publish this folder, if you want others to reuse the code.
