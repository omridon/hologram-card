# Prompts

Version 1.0 - 2026-12-27

Part A makes the picture and the clips. Part B is for an AI coding agent that works on the card. Replace everything in [SQUARE BRACKETS].

---

# Part A - Picture and clips

## Settings for every clip
1. Use an image-to-video tool that accepts a first frame and a last frame.
2. Use the same still for both. The clip then ends where it started, so it repeats cleanly.
3. Vertical, 720p, 8 seconds, one result.
4. Start a new, empty project for each clip.

Write the movement second by second. Say what must NOT happen. One small movement per time slot works; a list of five does not.

## A1 - Full-body still
Attach two real photos: one of your face, one of your whole body.
```
I attached two real photos of me. Photo 1 shows my face. Photo 2 shows my body, build and posture. Create one realistic full-length photo of this same person.

Face: copy my face from the photos exactly. Keep my real face shape, eyes, eyebrows, nose, ears, hairline, skin marks and skin texture. Do not beautify me, smooth my skin, make me younger, or make my face more symmetrical. Photo 1 is a close selfie, so correct the lens stretching and show my face as it looks from 3 metres away.
Expression: relaxed and friendly, a small natural smile with the mouth closed, eyes looking at the camera.
Body: the same build and proportions as in photo 2. Head upright, standing straight on to the camera, weight relaxed, both arms down at my sides, hands empty.
Clothes: [YOUR OUTFIT, for example: navy blazer, white shirt with an open collar, navy trousers, brown shoes].
Background: a plain, seamless, light grey studio wall and floor with soft, even light. No other people, no phone, no props, no text, no logos.
Format: vertical 9:16, the whole body from head to shoes, with some space above the head and below the shoes. It should look like an ordinary photo from a real camera, not an illustration or a 3D render.
```

## A2 - Idle clip (`media/idle.mp4`)
```
Animate this exact photo. Keep the same person, face, hair, clothes, shoes and plain light grey background from the first frame to the last. Locked tripod camera, full body in frame, one continuous shot.

0 to 1 second: they stand relaxed, arms at their sides, looking at the camera.
1 to 3 seconds: [ONE SMALL GREETING MOVE, for example: a casual two-finger salute from the right eyebrow, with a slight closed-mouth smile].
3 to 6 seconds: [ONE HELD POSE, for example: they cross their arms over the chest and hold the pose, calm and confident].
6 to 8 seconds: they lower their arms to their sides and stand exactly as in the first frame.

Their feet stay in place and the mouth stays closed. Smooth, natural movement. Silent. Nothing new appears.
```

## A3 - Talking clip (`media/talk.mp4`)
```
Animate this exact photo. Keep the same person, face, hair, clothes, shoes and plain light grey background from the first frame to the last. Locked tripod camera, full body in frame, one continuous shot.

They look at the camera and say in a warm, friendly, relaxed voice: "[YOUR GREETING, about 20 words, naming one button near the end]"

0 to 2 seconds: [THE SAME GREETING MOVE AS IN THE IDLE CLIP] as they say hi.
2 to 5 seconds: they talk with small, natural hand gestures at chest height.
5 to 7 seconds: as they say "[THE WORDS THAT NAME THE BUTTON]", they lean slightly forward and point with the right hand at the floor just in front of their feet.
7 to 8 seconds: they straighten up, lower their arms and stand exactly as in the first frame, mouth closed.

Their feet stay in place. Smooth, natural movement. Only their voice: no music, no text on screen. Nothing new appears.
```
The pointing move lines up with the buttons under the hologram. Keep the button name between seconds 5 and 7 in your recording too.

## A4 - Plain talking clip (optional)
Only if your greeting is longer than 8 seconds. The page repeats this clip until your voice ends. Set its path in `CARD.talkMore`.
```
Animate this exact photo. Keep the same person, face, hair, clothes, shoes and plain light grey background from the first frame to the last. Locked tripod camera, full body in frame, one continuous shot.

They look at the camera and talk calmly and confidently the whole time, like answering a question in a friendly interview.

0 to 1 second: they start talking, arms at their sides, then bring the hands up to chest height.
1 to 7 seconds: they keep talking with small, natural hand gestures at chest height and one small nod.
7 to 8 seconds: they lower their arms and stand exactly as in the first frame.

They do not wave or point. Their feet stay in place. Smooth, natural movement. No music, no text on screen. Nothing new appears.
```

## Check each clip before you use it
- The face still looks like you, from the first second to the last.
- Head and shoes stay in the picture the whole time.
- The camera and the wall do not move or change.
- Hands look normal.
- The last pose matches the first one.

If one fails, run the same prompt again. After about five failed tries, simplify the movement.

---

# Part B - Prompts for an AI coding agent

Give the agent this folder. It should read `CLAUDE.md` first.

## B1 - Set up my card
```
Read CLAUDE.md and README.md in this folder. I want my own hologram card.
First ask me, one question at a time: my name, my job title, the yellow line above my name, which buttons I want, and whether I want the desk view. Write my answers into the Scope section of CLAUDE.md.
Then fill in the CARD block in index.html and make contact.vcf from contact.example.vcf. Ask before you put my phone number or email anywhere.
Start preview_server.py and tell me what to open. Do not publish anything.
```

## B2 - Tune the hologram edge
```
My clips are in media/. Open the card in the local preview at 390 x 844.
Look at the hologram edge in the idle clip and in the talking clip. If wall shows through, or parts of me are missing, try keyThreshold values between 40 and 80 and show me a screenshot of the best one.
Change only keyThreshold unless you show me why that is not enough.
```

## B3 - Check the voice against the clip
```
Check that media/greeting.m4a fits media/talk.mp4.
1. Find where each spoken phrase starts and ends in my recording (loudness over time is enough).
2. Do the same for the clip's own sound track.
3. Report the gap for each phrase. Under 0.15 seconds is fine.
4. In the preview, tap "Tap to hear me" three times and measure the gap between the voice time and the clip time while it plays.
5. Tell me the second where I name each button, and set lightUp to match.
Do not speed up or stretch my recording. If a phrase is off, tell me which one.
```

## B4 - Click test
```
Test every button in the local preview at these sizes: 320x568, 360x640, 375x667, 390x844, 412x915, 430x932, 768x1024, and sideways at 844x390 and 667x375.
For each visible button check: it is fully on screen, it is at least 40 pixels high, its text is not cut off, no other element covers it at five points across it, and no two buttons overlap.
Repeat in the desk view, before and after "Lock me here". Use a fake camera stream for that.
Wait for the layout to settle before you measure. Report a table of what failed. Fix only what failed, then run it again.
```

## B5 - Add or remove a button
```
I want to [ADD / REMOVE] this button: [NAME], which opens [LINK OR FILE].
Update the Scope section of CLAUDE.md first.
Add it to the main panel and to the grid in the desk view. Keep the value in the CARD block, and hide the button when the value is empty.
Then run the click test at all sizes, upright and sideways, and tell me what changed in the layout.
```

## B6 - Publish
```
Run tools/build_site.py and show me the file list. Tell me which files hold personal details.
Wait for my yes. Then upload the site folder to [HOST]. After the upload:
1. Open the link signed out and tell me if a login wall shows.
2. Check that every file on the list loads and that my notes do not.
3. Run the click test on the live link, because the host may add a badge.
Do not rename the link, change access settings or let search engines in without asking me.
```

## B7 - The QR code
```
My final link is [LINK]. Run tools/make_qr.py --selftest, then make the QR code for that link.
Show me the PNG. Remind me to scan it with two phones before I print it.
Do not draw the code with an image model.
```

## B8 - Build it from scratch (without this kit)
```
Build one web page for phones, in a single HTML file with no libraries: a hologram greeting card of me.

Inputs: two 8-second vertical videos of me on a plain light grey wall (idle.mp4, mouth closed; talk.mp4, talking), one voice recording (greeting.m4a), a contact file and a few links. Put every editable value in one CARD object at the top of the script.

The hologram: draw the video on a canvas. Remove the wall by comparing each pixel with the wall colour at the left and right edge of its row, and keep wall-coloured areas that do not connect to the frame edge. Draw what is left as tinted dots whose opacity follows the video brightness, with a bright outline, a light beam, a ring platform, floating dust and a slight flicker. The figure forms out of particles when the page opens. Show a drawn stand-in figure until the videos exist.

The greeting: a "Tap to hear me" button plays my recording over the muted talking video. The recording is the clock: hold the video on its first frame until the voice starts, then keep the video on the voice with small speed changes, and jump for gaps over 0.3 seconds. Fetch both files in the background so the first tap starts them together. When the voice ends, return to the idle video from its first frame. Let a button glow while my voice names it.

Buttons: Save contact (a link to the .vcf with no download attribute), LinkedIn, My website, See my CV, Watch my video (opens a full-screen player and loads the file only on tap). Hide a button when its value is empty.

Desk view: a button opens the back camera behind the hologram. I can drag the hologram, change its size with a slider and lock it. After the lock it follows the phone's motion sensor and the buttons show again.

Layout: the figure stands between the header and the button panel on any phone height. Support a phone held sideways. Leave room for a host badge at the bottom. Ask search engines to stay away.

Before you write code, ask me which of these parts I want, and build only those.
```
