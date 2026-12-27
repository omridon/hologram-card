# Lessons: what went wrong, and the fix

Version 1.0 - 2026-12-27

Each line is a real problem from building the first card. Read it before you start, and again when something looks off.

## Scope
| What happened | Fix |
|---|---|
| The first page was built from a video's transcript only. It missed the look, the layout and the prompts shown on screen. | Watch the reference frame by frame. The words are not the product. |
| A button nobody asked for was built, because the reference video had one. It cost a clip and a script, and was thrown away. | Agree the list of buttons first and write it in `CLAUDE.md`. A reference is a guide, not a feature list. |
| The card kept growing. | Before each change ask: does it serve the greeting, one of the agreed buttons, or the desk view? If not, leave it. |

## Picture and clips
| What happened | Fix |
|---|---|
| The first AI picture did not look like the owner. | Use two real photos (face and body). Ask for "do not beautify". Reject a face that is not yours. |
| A long list of movements produced a mess. | Write the movement second by second. One small movement per time slot. Say what must not happen. |
| The clip did not repeat cleanly. | Use the same still as the first and the last frame. |
| The video tool gave the clip an AI voice. | Record your own voice. The page always mutes the clip. |
| Free video tools refuse or slow down at busy hours and have daily credits. | Test a prompt on the cheapest setting first. Check the cost before each run. |

## Hologram
| What happened | Fix |
|---|---|
| The wall was lit unevenly, so one fixed wall colour left patches. | Read the wall colour at both edges of every row and blend across the row. |
| A white shirt inside a dark jacket vanished with the wall. | Remove a wall-coloured area only when it connects to the frame edge. |
| Bright fingers vanished. | Warm (skin) colours always count as the figure. |
| Grey shoe shadows stayed on the floor. | Treat untinted shadows near the bottom of the frame as wall. |
| A cartoon stand-in flashed for a moment while a clip loaded. | Hold the last real picture. Show the stand-in only when no video ever loaded. |
| Clips froze instead of repeating in the local preview. | Python's plain web server cannot jump inside a video. Use `preview_server.py`. |

## Greeting sync
| What happened | Fix |
|---|---|
| On a phone the voice and the mouth drifted apart. The page started them separately and never corrected. | Make the voice the clock. Hold the clip on its first frame until the voice starts, then keep the clip on the voice. |
| The first tap was late, because the clip only started loading then. | Fetch the voice and the talking clip whole, in the background, once the idle clip plays. |
| The pose jumped when the greeting ended. | End the talking clip in the idle clip's first pose, and restart the idle clip from its first frame. |
| The greeting kept playing behind another app. | Stop it when the page goes to the background. |
| Some phones block video until the first touch. | Start the idle clip again on the first touch. |

## Layout
| What happened | Fix |
|---|---|
| A phone held sideways shrank the hologram to a tiny figure. | Give sideways phones one row of buttons and a small header. |
| In the desk view the name sat on the hologram's face. | Let the name float above the head and follow the hologram. |
| A button ran off the edge on a 320-pixel phone. | Test at 320 x 568. Use smaller text and padding under 374 pixels. |
| A fifth button did not fit in two rows. | Use three rows, pack them tighter on short phones, and test every size again. |
| The host pinned its badge on top of a button. | Measure the badge and leave room under the buttons (`--hostbar`). |

## Contact, publishing and the QR code
| What happened | Fix |
|---|---|
| "Save contact" downloaded a file instead of opening the contact. | Link to the `.vcf` without a `download` attribute. An iPhone then shows the contact. Android always downloads first, so the page shows a short hint. |
| The new site asked every visitor to sign in. | Some hosts put a login wall on new sites by default. Open the link signed out and turn the wall off. |
| The whole project folder nearly went online, notes and source photos included. | Upload only the folder that `tools/build_site.py` builds. |
| The link had a random name. | Rename it before you make the QR code. The old name stops working. |
| An image model drew a QR code that did not scan. | Make the code from the final link with `tools/make_qr.py`. |
| A 20 MB video made the page heavy. | Load the video only when its button is tapped. Export a smaller file if you can. |

## Testing
| What happened | Fix |
|---|---|
| "It works" turned out to mean "it works on a laptop". | Say where each test ran: desktop preview or real phone. The phone is the real test. |
| Measurements taken right after the page opened were wrong. | Wait about a second for the layout to settle, then measure. |
| A fake camera stream hung the desk view in tests. | Use a canvas that repaints on a timer as the fake camera. |
| Timing tests in a hidden browser tab were slow and jumpy. | Keep the test tab visible while you measure sync. |
| A sync figure looked bad once and never again. | One bad sample can be the test tab stalling. Repeat on a fresh load before you change code. |
