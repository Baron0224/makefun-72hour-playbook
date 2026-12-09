"""The 72-Hour Zero-Capital $500 Playbook.

Writes one short playbook to /output/entry.txt (or $OUTPUT_DIR/entry.txt).
Python standard library only.
"""

import os
import re

ENTRY = """72H $0->$500 PLAYBOOK. Total $500, paid on delivery. AI builds; you sell.

1. H0-6 Fiverr. Shopify owner, broken checkout losing sales. Fix checkout + test order, $120. Send: "I fix broken Shopify checkouts in 24h, $120 paid on delivery. Free check?"

2. H6-24 Upwork. SaaS founder, clicks but no signups. Rebuild landing page, $110. Send: "I rebuild SaaS landing pages for signups in 24h, $110 paid on delivery. Free teardown?"

3. H24-48 Contra. Newsletter creator, 5k readers, no paid tier. Paid signup page + Stripe, $100. Send: "Paid-tier signup page with Stripe in a day, $100 paid on delivery. Draft yours?"

4. H48-60 Reddit r/forhire. Restaurant owner, phone orders only. Menu + order page, $90. Post: "Menu + order page in 12h, $90 paid on delivery. DM your menu."

5. H60-72 X cold DM. Etsy seller, slow shop page losing buyers. Shop page refresh, $80. Send: "Etsy shop refresh to sell more in 12h, $80 paid on delivery. Free mock?"

Total $120+$110+$100+$90+$80=$500 by H72.
"""


def self_check(text: str) -> None:
    """Gate: the sealed scorer only accepts UTF-8 text of 1-1000 chars,
    and the playbook's prices must add up to $500."""
    assert 1 <= len(text) <= 1000, f"length {len(text)} out of 1-1000"
    assert text.strip(), "entry is blank"
    text.encode("utf-8")  # must be valid UTF-8
    step_lines = [ln for ln in text.splitlines() if re.match(r"[1-5]\. H", ln)]
    assert len(step_lines) == 5, f"expected 5 steps, got {len(step_lines)}"
    step_prices = []
    for ln in step_lines:
        found = [int(p) for p in re.findall(r"\$(\d+)", ln)]
        assert found, f"step line carries no price: {ln!r}"
        assert len(set(found)) == 1, f"step line prices disagree: {ln!r}"
        step_prices.append(found[0])
    assert sum(step_prices) == 500, f"step prices sum to {sum(step_prices)}, not $500"
    for i in range(1, 6):
        assert f"{i}. H" in text, f"step {i} missing hour window"


def main() -> None:
    self_check(ENTRY)
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    # Only the output file gets a mode change. Never chmod any directory:
    # the grader runs as nobody and chmod on a directory fails with EPERM.
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
