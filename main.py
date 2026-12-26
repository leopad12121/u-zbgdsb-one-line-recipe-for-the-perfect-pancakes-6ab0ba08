#!/usr/bin/env python3
"""Write the one-line pancake recipe to /output/entry.txt.

The competition asks for one sentence of 200 characters or fewer: a
complete fluffy-pancake recipe someone could cook tonight. The line
states the flour-to-liquid ratio (200g flour to 300ml buttermilk),
the leavening (baking powder plus soda, with the buttermilk as
their acid), the rest (10 minutes), the pan heat (medium, in brown
butter) and the flip cue (bubbles pop and edges set), and it lands
one memorable trick: the egg white, stiff-whipped and folded in
after the rest, is what makes the stack tall instead of merely
leavened, while the brown butter makes it taste like more than
breakfast.

Set MAKEFUN_OUTPUT_DIR to redirect the output directory for local
tests; by default the entry is written to /output/entry.txt.
"""

import os
from pathlib import Path

MESSAGE = (
    "Whisk 200g flour, 2 tsp baking powder, 1/2 tsp soda, 300ml "
    "buttermilk and a yolk; rest 10 min, fold in stiff-whipped "
    "white, fry ladles in brown butter on medium, flip when "
    "bubbles pop and edges set."
)


def main() -> None:
    assert "\n" not in MESSAGE, "entry must be a single line"
    assert MESSAGE.strip(), "entry must not be only white space"
    assert 1 <= len(MESSAGE) <= 200, f"length {len(MESSAGE)} outside 1-200"

    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    entry_path = output_dir / "entry.txt"
    entry_path.write_text(MESSAGE + "\n", encoding="utf-8")
    entry_path.chmod(0o644)
    print(f"wrote {len(MESSAGE)} chars to {entry_path}")


if __name__ == "__main__":
    main()
