# Hologram card - rules for every agent that works here

Version 1.0 - 2026-12-27

Read this before you change or suggest anything.

## What this is
A greeting card on a phone web page. People open it from a QR code. It shows the owner as a hologram, plays one short greeting in their real voice and offers a few buttons. It is not a CV reader and not a chatbot.

## Scope
Ask the owner which parts they want, write the answer here, then build only that.

- Owner: (name)
- Greeting: one recording, about 8 seconds.
- Buttons: (for example: Save contact, LinkedIn, See my CV)
- Desk view ("Put me on your desk"): yes or no.
- Scope agreed on: (date)

## Rules
1. **Scope first.** Do not add or suggest a feature that is not in the list above. A reference video or another card is a guide for the look. It is not a feature list. Add a feature only when the owner asks for it in their own words.
2. **Facts come from the owner.** Take names, titles, numbers and links only from the owner's files or messages. If you do not know something, ask. Do not guess.
3. **One place for personal values.** They live in the `CARD` block of `index.html`, in `contact.vcf` and in `media/`. Do not put them anywhere else.
4. **Keep it one file.** Do not add a library, a framework or a build step without the owner's yes.
5. **Say what you tested, and where.** "Tested in the desktop preview at 390 pixels wide" is different from "tested on a real phone". Never say "tested" for something you only read.
6. **Publishing needs a yes each time.** Uploading, renaming the link, turning off an access wall and letting search engines in each need the owner's yes in chat. Upload only the `site/` folder that `tools/build_site.py` builds.
7. **Privacy.** A phone number or an email goes on the card only where the owner approved it. Tell the owner that everything on the card is open to anyone with the link.
8. **QR code last.** Make it with `tools/make_qr.py` from the final link. Never ask an image model for it.
9. **Use the real voice.** The talking clip is always muted. Do not use an AI voice as the owner's voice.

## Before you say "done"
Run the checklist in `docs/BUILD_GUIDE.md`, step 7. Report what passed, what failed and what you could not check.
