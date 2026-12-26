"""Empty Mug, 3 PM: The Refill Text.

Candidates considered (judge brief: on-subject mug text at 3 PM first, then
one clear beat with a specific surprising detail, clean office humor, a
desperate/dramatic mug voice, and tight punchy wording; pun only as spice):

1. "It's 3 PM and I'm empty. Please refill me with coffee."
   Rejected: exactly the generic request every entrant writes; no beat.
2. "3 PM status: empty mug, full inbox. One of us can be fixed in
   30 seconds. Please choose wisely."
   Strong and tight, but the mug's voice is more narrator than desperate,
   and the inbox joke could belong to any desk object.
3. "Emergency: it's 3 PM, I'm empty, and someone put a tea bag near me.
   Refill me before I lose my identity."
   Specific and clean, but the tea-bag threat is a familiar coffee joke.
4. "3 PM. I'm empty, and the office plant just offered me its water.
   Refill me before I accept and we both regret it."
   Surprising and charming; the plant steals a little of the mug's voice.
5. "It's 3 PM. I'm empty and the stapler has started calling me 'decor'.
   Refill me before I believe it."
   Tight, but 'decor' is abstract next to a concrete fate.
6. Pen-holder draft (below): the threat is the one fate only an empty
   desk mug faces, the highlighters land as a specific final image, and
   the plea stays desperate, dramatic, clean, and clearly a text.
   Chosen as the strongest single beat.
"""

import os

# Revision: the first draft ran 172 characters, over the 159 gate, and
# opened with throat-clearing. Cut "Hi", "completely", "just looked at me
# like I could be" and "the whole" so the timestamp hits first, the threat
# arrives in one beat, and "highlighters" still gets the last word.
# Checked again before submit: 119 characters, inside the 159 gate,
# and the pen-holder threat still lands before the plea.
TEXT = (
    "3 PM. I'm empty, and someone just eyed me as a pen holder. "
    "Refill me before I spend the afternoon holding highlighters."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(TEXT)


if __name__ == "__main__":
    main()
