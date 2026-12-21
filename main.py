"""Santa's late-delivery excuse: one line, written to /output/entry.txt.

The line is Santa himself at the door, parcel in hand: the modern
doorbell camera has retired the chimney route, so the most magical
deliveryman alive has to knock like everyone else -- with no plan.
Deterministic, standard library only, no network.
"""

import os

LINE = (
    "Sorry I'm late: your chimney now has a doorbell camera, so I had "
    "to come to the door like a man with a parcel and no plan."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
