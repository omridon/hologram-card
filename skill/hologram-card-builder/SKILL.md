---
name: hologram-card-builder
description: "Build a hologram greeting card web page, from a photo to a live link and a QR code. Use for: hologram card, QR greeting card, digital calling card. Not for: normal websites or slide decks."
---

# hologram-card-builder

Version 1.0 - 2026-12-27

Use this skill when someone wants a hologram greeting card: a phone web page that shows them as a hologram, plays a short greeting in their own voice and offers a few buttons. People open it from a QR code.

The code is in the hologram card kit. This skill is in the kit's `skill` folder, so the kit root is two folders up. If you cannot find the kit, ask the owner where it is. Do not rebuild the page from memory.

Kit files you will use:
- `index.html`: the whole card. Edit only the `CARD` block.
- `docs/PROMPTS.md`: prompts A1 to A4 for the picture and clips, B1 to B8 for coding jobs.
- `docs/BUILD_GUIDE.md`: the owner's steps and the test checklist.
- `docs/LESSONS.md`: known problems and fixes.
- `tools/build_site.py`, `tools/make_qr.py`, `preview_server.py`.

## Hard rules
1. Agree the scope before you build. Build only the agreed parts. Why: a reference video is a guide, not a feature list, and each extra part costs clips, recordings and tests.
2. Take names, titles, numbers and links only from the owner. If you do not know one, ask. Do not guess.
3. Publish, rename the link, change access settings or let search engines in only with the owner's yes in chat, each time.
4. Upload only the folder that `tools/build_site.py` builds. Why: the project folder holds notes and source photos.
5. Put a phone number or an email on the card only where the owner approved it. Tell the owner that anyone with the link can see everything on the card.
6. Use the owner's real voice. The talking clip is always muted.
7. Make the QR code last, from the final link, with `tools/make_qr.py`. Never ask an image model for it.
8. Say where each test ran: desktop preview or real phone. Do not say "tested" for something you only read.
9. The owner runs the image and video tools and pays their credits. Give one prompt at a time and say what a good result looks like.

## Steps
1. Scope.
   - a. Ask which buttons the owner wants. Offer: Save contact, LinkedIn, My website, See my CV, Watch my video.
   - b. Ask whether they want "Put me on your desk".
   - c. Agree the greeting: about 8 seconds, about 20 words, one button named near the end.
   - d. Write the answers in the Scope section of the project's `CLAUDE.md`.
2. Start from the kit.
   - a. Copy the kit to the owner's project folder.
   - b. Run `python preview_server.py` and open http://localhost:8766. A stand-in figure shows until the clips exist.
3. Picture. Give the owner prompt A1. Ask for two real photos: face and body. If the face is not theirs, they run it again.
4. Idle clip. Give prompt A2. The same still is the first and the last frame. Check the clip against the list in `PROMPTS.md`.
5. Talking clip. Give prompt A3 with the greeting in it. The pointing move sits at seconds 5 to 7.
6. Voice.
   - a. The owner records the greeting on a phone, in one take, at the pace of the talking clip.
   - b. Compare the phrase starts in the recording with the clip (prompt B3). Under 0.15 seconds is fine.
   - c. Do not speed up or stretch the recording.
7. Details.
   - a. Fill in the `CARD` block. An empty `website` or `story.video` hides its button.
   - b. Make `contact.vcf` from `contact.example.vcf`. Ask before you add a phone number or an email.
   - c. Set `lightUp` to the seconds where the voice names a button.
8. Tune. Look at the hologram edge. Raise `keyThreshold` if wall shows. Lower it if parts of the person are missing.
9. Test in the desktop preview.
   - a. Run the click test (prompt B4) at nine screen sizes, upright and sideways, and in the desk view.
   - b. Tap the greeting three times. The gap between voice and clip should stay under 0.15 seconds.
   - c. Report what passed, what failed and what you could not check.
10. Publish, only after the owner's yes.
    - a. Run `python tools/build_site.py`. Show the file list.
    - b. Upload the `site` folder to a static host with https.
    - c. Open the link signed out. If a login wall shows, tell the owner and ask before you turn it off.
    - d. Run the click test on the live link. A host badge may cover a button.
11. Link and QR code.
    - a. Agree a clear link name with the owner and rename before the QR code. The old name stops working.
    - b. Run `python tools/make_qr.py --selftest`, then make the code from the final link.
    - c. Ask the owner to scan it with two phones before printing.
12. Phone test. The owner runs the checklist in `BUILD_GUIDE.md`, step 7, on a real phone. Fix what they report, then test again.
13. Write down the version, the date, what changed and what is still not tested.

## Pitfalls
- Building from a transcript or a description of a reference video. Watch it frame by frame first.
- Adding a button because the reference has it.
- Accepting an AI picture that does not look like the owner.
- Starting the voice and the clip separately. The voice must be the clock.
- Using `python -m http.server` for the preview. Clips freeze. Use `preview_server.py`.
- Measuring the layout right after the page opens. Wait about a second.
- Saying "works" after a desktop test only.
- Making the QR code before the link is final.
- Uploading the whole project folder.
- More in `docs/LESSONS.md`.

## Example (illustrative)
Owner: "I want a hologram card for a conference next month."
1. You ask for the buttons. They pick Save contact and LinkedIn, no desk view.
2. You write the scope, copy the kit and show the stand-in preview.
3. You give prompt A1. They send a still. The face is right.
4. You give A2, then A3 with their greeting. They send two clips and a voice recording.
5. You fill in `CARD`, hide the unused buttons, set `lightUp`, and run the tests. You report: "Click test passed at nine sizes in the desktop preview. Not tested on a phone."
6. They say yes to publishing. You build `site`, upload it, check it signed out, and make the QR code from the final link.

## Stop and ask the owner when
- The request needs a part that is not in the agreed scope.
- A fact is missing: a link, a title, a number.
- A step publishes, renames, deletes or changes who can see the page.
- A file to upload holds something private that the owner did not approve.
- A clip fails the check list five times. Simplify the movement together.
