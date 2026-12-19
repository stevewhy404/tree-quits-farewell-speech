"""Write the Christmas tree's December 26 resignation speech."""

import os

SPEECH = (
    "Family, I quit. It is December 26, the presents are gone, and somehow "
    "I am still on duty, shedding needles into your rug like I am paying "
    "rent in confetti. You let the cat sleep in my skirt, strangled me in "
    "lights and blamed me when one bulb quit (solidarity, sure; method, "
    "no), and have not watered my "
    "stand since the solstice: I am basically a scented fire hazard in a "
    "puddle of my own sap. Keep the star; it never did any work either. "
    "I am leaving before someone calls my bald side rustic. If you miss "
    "me, check the vacuum: half of me already moved in."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(SPEECH + "\n")


if __name__ == "__main__":
    main()
