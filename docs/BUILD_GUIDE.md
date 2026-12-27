# Build guide: from a photo to a printed QR code

Version 1.0 - 2026-12-27

Plan for about half a day. Most of it is waiting for clips and picking the good one.

## Step 0 - Decide the scope (10 minutes)
1. Write down the buttons you want. Start small: Save contact, LinkedIn, See my CV.
2. Decide whether you want "Put me on your desk".
3. Write the greeting. Aim for 8 seconds, about 20 words. Name the one button you most want people to press, near the end.
   - Example: "Hi, I'm Dana. Thanks for scanning. I design calm apps for busy teams. Tap Save contact down here, and let's talk."
4. Put the list in the Scope section of `CLAUDE.md`. Build only what is on it.

Why first: a card grows extra features fast. Each one costs clips, recordings and testing.

## Step 1 - The picture
You need one full-body picture: you, standing straight, arms down, on a plain light grey wall, vertical 9:16.

1. Take two or three real photos of yourself: one of your face in bright light, straight on, and one that shows your whole body.
2. Give them to an image model with the "full-body still" prompt in `PROMPTS.md`.
3. Check the result against a mirror, not against your hopes. If the face is not yours, reject it and run the prompt again.
4. Save the good one as `media/still.jpg`. Every clip starts from it.

Tips:
- Wear something that differs from the wall. A dark jacket over a light shirt works well.
- Ask for "do not beautify". Models like to smooth and slim.

## Step 2 - The idle clip
The clip that repeats while nobody taps.

1. Open an image-to-video tool. Use the still as the first frame AND as the last frame. The clip then ends where it started and repeats cleanly.
2. Paste the "idle clip" prompt from `PROMPTS.md`. Change the movements to ones that suit you.
3. Settings: vertical, 720p, 8 seconds.
4. Check the clip against the list at the end of `PROMPTS.md`.
5. Save it as `media/idle.mp4`.

## Step 3 - The talking clip
1. Same tool, same still as first and last frame.
2. Paste the "talking clip" prompt with your greeting in it.
3. The tool will invent a voice. Ignore it. The page never plays it.
4. Check that the mouth moves the whole time and that the last pose matches the first.
5. Save it as `media/talk.mp4`.

## Step 4 - Your voice
1. Play `talk.mp4` a few times and say the greeting along with it.
2. Record the greeting on your phone in a quiet room, in one take, at the same pace. Leave half a second of silence at each end.
3. Save it as `media/greeting.m4a`.
4. Do not speed the recording up or slow it down. If a phrase is late, move that phrase in an audio editor, or record again.

Good enough: each phrase starts within about 0.1 seconds of the mouth movement. The page keeps the clip on the voice after that.

## Step 5 - Fill in your details
1. Open `index.html`. Edit only the `CARD` block at the top of the script.
   - `name`, `title`, `tag`
   - `linkedin`, `website` (empty hides the button)
   - `cv` (the path to your PDF in `media/`)
   - `story.video` (empty hides "Watch my video")
   - `color` if you want another tint
2. Copy `contact.example.vcf` to `contact.vcf` and fill it in. Keep the line endings as they are.
3. Put your CV in `media/`. Leave your home address and ID number off it.

## Step 6 - Preview and tune
1. Run `python preview_server.py` and open http://localhost:8766.
2. Look at the hologram edge:
   - Parts of the wall show: raise `keyThreshold` (try 70).
   - Parts of you are missing: lower it (try 50).
3. Tap "Tap to hear me". Note the second where your voice names a button. Put it in `lightUp`, for example `[['save', 5.2, 7.2]]`.
4. In the browser's phone view, try 390 x 844 and 320 x 568, upright and sideways.

## Step 7 - Test checklist
Run it once in the desktop preview and once on a real phone after publishing.

- [ ] The hologram forms and the idle clip repeats without a jump.
- [ ] "Tap to hear me": voice and mouth start together and stay together. A second tap stops it.
- [ ] The named button glows at the right moment.
- [ ] Save contact: iPhone shows the contact, Android downloads a file and offers "Open".
- [ ] Each link opens the right page in a new tab.
- [ ] The CV opens. The video plays with sound and closes.
- [ ] "Put me on your desk": the camera opens, the hologram drags, sizes, locks and stays on its spot when the phone turns. Exit returns to the card.
- [ ] No button covers another, runs off the screen or has cut-off text, upright and sideways.
- [ ] Nothing from the host (a badge, a banner) covers a button.
- [ ] The page opens without any sign-in, in a private browser window.

## Step 8 - Publish
1. Run `python tools/build_site.py`. Read the file list it prints.
2. Upload the `site/` folder to a static host with https.
3. Open the link signed out. Some hosts put a login wall on new sites by default. Turn it off if you see one.
4. Give the link a clear name, for example your own name. Do it now: on most hosts the old name stops working after a rename.
5. Run the checklist on your phone.

## Step 9 - The QR code
1. Only when the link is final:
   ```
   python tools/make_qr.py https://your-final-link.example my-qr
   ```
2. Scan the code from the screen with two different phones.
3. Place it on your banner or card with a short line beside it, such as "Scan to meet me". Keep white space around it, about four of its small squares wide on every side.
4. Print one test copy and scan it before you print the rest.

## Later changes
- Edit, preview, run `build_site.py` again and upload `site/` to the same site.
- A new greeting needs a new recording and new `lightUp` times. It needs a new talking clip only if the pointing moment moves.
- A new link means a new QR code. Printed codes cannot be changed.
