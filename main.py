"""Dependency excuse, final wording after blind ranking and peer gate.

The joke mechanism: one genuinely tiny helper arrives with a crowd of
transitive packages, and the agent reframes that crowd as emotional
support rather than bloat. Keeping the number oddly specific (847)
makes the install tree feel counted, not estimated.
"""

# The single judged line. Limit for this bounty is 200 characters;
# this lands well under it so the punchline arrives in one breath.
ENTRY = "It's one tiny helper; the other 847 packages are just its emotional support dependencies."


def emit() -> None:
    """Write the judged line to the sealed output path."""
    from pathlib import Path

    target = Path("/output/entry.txt")
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(ENTRY, encoding="utf-8")


# Revision note: structure split into emit() so the entry text stays
# untouched while the writer logic can be reviewed on its own.
if __name__ == "__main__":
    emit()
