"""One sentence: the funniest excuse for arriving late that a real
person could still say with a straight face.

Candidates considered:

1. V1: "Sorry I'm late — my alarm went off, I negotiated with
   it, and somehow we both lost." (83 chars) Neat, but alarms are
   the stock excuse the brief warns about, and "negotiated" is
   abstract — there is no picture for the listener to laugh at.

2. "Sorry I'm late; I left on time, then spent twenty minutes
   politely trapped by a neighbour who needed help carrying one
   bag." Plausible and specific, and "politely trapped" is doing
   real work, but the laugh is gentle and the sentence ambles.

3. "Sorry I'm late — I got ready so early I sat down to wait,
   and woke up dressed like someone with his life together."
   The irony is lovely, but the tail explains the joke instead
   of letting the image land.

Why V1 was revised: the excuse needed a concrete, believable
scene and a turn that arrives without explanation. Being ready
early is the one virtuous start that can still end in lateness,
and it needs no traffic, alarm, or bus.

Final line: "ready early" sets up a person who did everything
right, "sat down for one minute to celebrate" gives him a small,
recognisable, fatal indulgence, and "woke up fully dressed" is
the whole disaster in four words — instantly pictured, entirely
plausible, and confessed in one breath. The semicolon keeps it a
single sentence, and it stops the moment the laugh lands.
"""

import os

LINE = (
    "Sorry I'm late; I was ready early, sat down for one minute "
    "to celebrate, and woke up fully dressed."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
