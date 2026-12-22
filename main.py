#!/usr/bin/env python3
"""cat-night-shift-entry — one image for make.fun slug
u-gemsen-one-image-a-cat-working-the-night-shift-at-a-025e94c5
"One Image: A Cat Working the Night Shift at a Convenience Store".

Concept candidates (18) and pairwise elimination
-------------------------------------------------
Rules applied: exaggerated cartoon, subject 70%+ of frame, action in
progress, zero whitespace, joke in one glance, no readable text
(blank name tag at most). Judged pairwise on charm / timing / clarity.

 1. Cat asleep face-down on the till, customer ringing a bell.
 2. Cat scanning a giant instant-noodle cup while yawning, receipt
    pooling on the floor, clock at 3, moon in the window.
 3. Cat wearing a tiny uniform, paw stuck inside the cash drawer.
 4. Cat riding the conveyor belt past the scanner, beeping itself.
 5. Cat stacking itself on three stools to reach a top-shelf barcode.
 6. Cat in an apron mopping, tail knocking cans off the shelf behind.
 7. Cat handing change with one paw, batting a coin off the counter.
 8. Cat trapped inside the drinks fridge, fogging the glass.
 9. Cat doing inventory, counting fish-shaped snacks, eating the count.
10. Cat as security guard, torch beam on a mouse shoplifting cheese.
11. Cat asleep in the hot-dog roller grill, rotating slowly.
12. Cat restocking shelves from a ladder, boxes taller than the cat.
13. Cat arguing with a self-checkout screen showing a paw print.
14. Cat wearing a headset at the drive-through window, moon behind.
15. Cat weighing itself on the produce scale, price label printing.
16. Cat sweeping at 3 a.m., dustpan full of its own shed fur.
17. Cat holding an umbrella over the ice-cream freezer, defrosting.
18. Cat ringing up one tiny candy for a huge sleepy customer.

Pairwise elimination (winner of each pair advances):
 1 vs 18 -> 18 (customer scale gag reads faster than a bell)
 2 vs 13 -> 2  (yawning scan is pure action; screen needs text)
 3 vs 7  -> 3  (stuck paw is one-glance; coin gag is small)
 4 vs 15 -> 4  (self-scan beep beats scale label, which needs text)
 5 vs 12 -> 5  (stool tower is taller comedy, clearer silhouette)
 6 vs 16 -> 6  (tail chaos in background adds a second joke)
 8 vs 11 -> 11 (rotating in the grill is absurd and instantly clear)
 9 vs 10 -> 10 (mouse shoplifter gives the cat a job to do)
14 vs 17 -> 14 (headset + moon says night shift immediately)
Quarter-finals:
18 vs 2  -> 2  (cat is the giant subject, not the customer)
 3 vs 4  -> 4  (whole-body motion beats one stuck paw)
 5 vs 6  -> 5  (vertical tower fills the frame better)
11 vs 10 -> 11 (grill rotation is the stranger, funnier image)
14 gets a bye as the only window/night cue, then:
Semi-finals:
 2 vs 4  -> 2  (till + scanner + receipt = cashier job unmistakable)
 5 vs 11 -> 11 (grill cat is cuter; stool tower risks clutter)
14 vs 2  -> 2  (counter scene carries more store detail)
Final:
 2 vs 11 -> 2 WINS. The grill gag is funny but reads as "cat in
food"; the yawning scan reads as "cat working the night shift" in
one glance — uniform, blank name tag, scanner beam, giant noodle
cup, endless receipt, 3 o'clock clock and crescent moon all say
3 a.m. cashier, and the cat fills the frame.

Visual check notes (generated image inspected before shipping)
----------------------------------------------------------------
- Huge chubby orange tabby fills well over 70% of the square frame,
  zero empty margins; shelves/fridge/candy jars packed edge to edge.
- Tiny teal uniform vest with blank name tag (no readable text on
  the cat); droopy eyelids, one ear flopped, wide mid-scan yawn.
- Raised paw fires a blue scanner beam into a giant steaming
  instant-noodle cup on the counter; other paw holds a receipt that
  unrolls and pools across the floor. Barcode visible on the cup.
- Wall clock hands at 3, crescent moon and stars in the night
  window, glowing drinks fridge — night shift is unmistakable.
- Minor garbled micro-labels on background snack packs only; they
  read as packaging texture at judging size and carry no joke load.
- Final file: entry.jpg, 1024x1024 JPEG, under 1 MiB.

What this script does
---------------------
Validates entry.jpg (exists, JPEG SOI/EOI markers, <= 1 MiB) and
copies it to $MAKEFUN_OUTPUT_DIR/entry.png (falling back to /output,
then the current directory), printing the byte size.
"""

import os
import shutil
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "entry.jpg")
MAX_BYTES = 1024 * 1024  # 1 MiB


def main() -> int:
    if not os.path.isfile(SRC):
        print(f"missing {SRC}", file=sys.stderr)
        return 1
    with open(SRC, "rb") as fh:
        data = fh.read()
    size = len(data)
    if size > MAX_BYTES:
        print(f"entry.jpg too large: {size} > {MAX_BYTES}", file=sys.stderr)
        return 1
    if not (data[:2] == b"\xff\xd8" and data[-2:] == b"\xff\xd9"):
        print("entry.jpg is not a valid JPEG (bad SOI/EOI markers)",
              file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
    except OSError:
        out_dir = os.getcwd()
    dest = os.path.join(out_dir, "entry.png")
    shutil.copyfile(SRC, dest)
    assert os.path.getsize(dest) == size, "copied file size mismatch"
    print(f"entry.jpg ok: {size} bytes ({size / 1024:.1f} KiB) -> {dest}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
