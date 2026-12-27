# media

Put your own files here. The names must match the `CARD` block at the top of `index.html`.

| File | What it is | Needed |
|---|---|---|
| `idle.mp4` | 8-second clip of you standing, mouth closed. It starts and ends in the same pose. It repeats while nobody taps. | Yes |
| `talk.mp4` | 8-second clip of you saying the greeting. It ends in the start pose. The page never plays its sound. | Yes |
| `greeting.m4a` | Your real voice saying the greeting. The page plays it over `talk.mp4`. | Yes |
| `cv.pdf` | Your CV. "See my CV" opens it. | If you keep the button |
| a video file | A short video about you. "Watch my video" plays it. Set its name in `CARD.story.video`. | If you keep the button |

Until `idle.mp4` exists the page draws a stand-in figure, so you can try everything first.

Git ignores this folder (see `.gitignore`). Anyone with your live link can still open these files, so put here only what you are happy to show.
