"""Write the cold-email formula entry to MAKEFUN_OUTPUT_DIR/entry.txt."""

import os

ENTRY = """FILL IN 60 SECONDS: one real trigger, one costly pain, one true proof.

SUBJECT (pick one)
1. {{first_name}}, quick idea for {{company}}
2. Saw {{trigger}} at {{company}}
3. How {{peer}} cut {{metric}} by {{%}}
4. Who owns {{process}} at {{company}}?

EMAIL
Hi {{first_name}} — saw {{trigger: hire/launch/expansion/post}} at
{{company}}. Teams at that stage usually lose {{pain: hours, deals,
errors}} to {{process}}.

We help {{team}} fix that with {{product}}: {{peer}} cut {{metric}}
{{result}} in {{timeframe}}, without {{feared cost or effort}}.
(Use a result you can prove; never invent one.)

Worth a look? Reply “send” and I’ll share the 3-step breakdown for
{{company}} — no deck, no call unless you ask.

— {{name}}, {{title}}

FOLLOW-UP (day 3, same thread)
Hi {{first_name}}, floating this up: want the 3-step breakdown, or
should I close the loop? Reply “send” or “close” and I’ll act on it
either way.
P.S. Wrong person? Tell me who owns {{process}} and I’ll leave you be.
"""


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.path.join(
        os.path.dirname(os.path.abspath(__file__)), "output"
    )
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="\n") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
