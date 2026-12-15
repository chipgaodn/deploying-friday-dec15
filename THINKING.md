# Thinking — One Line, Real Pain: Deploying on a Friday

## The idea

The stock Friday-deploy jokes all run the same circuit: push at
4:59, pager at 3 a.m., weekend cancelled, rollback by sunrise.
Anyone who has shipped before a weekend has heard every one of
them, so the line needed a different room to stand in. The room
chosen here is a crime scene — but with a twist about who finds
it and when. Friday's deployer does not suffer immediately; the
damage is discovered later, by Monday, like a body found after
the weekend. And the deployer cannot even claim innocence,
because version control has already taken their fingerprints.

## Why this shape

1. **On-topic in four words.** "Deploying on Friday" lands the
   subject before the joke starts, so no setup is wasted.
2. **A delayed victim.** Giving the crime scene to Monday, not
   to the deployer, captures the real Friday-deploy feeling:
   you walk away clean and someone else opens the door on the
   mess. That handoff is the recognisable pain.
3. **The second clause convicts.** Fingerprints are what a
   careful criminal avoids; commit history is what a developer
   cannot avoid. Putting the two together makes the deployer
   both culprit and evidence.
4. **No stock props.** No pager, no coffee, no "works on my
   machine", no 4:59 timestamp. The imagery is forensic instead
   of on-call, which is fresher in a crowded field.
5. **Tight.** An earlier draft explained itself with "basically"
   and "helpfully" and ran past the character cap; cutting those
   hedges made the sentence deadpan, which suits a crime report.

## Drafts considered

- The pager requesting changes at 3 a.m. — the pager-as-reviewer
  gag is well worn in this exact genre.
- The outage spending the weekend "finding itself" — gentle and
  likeable, but softer than the brief's "real pain".
- A rollback watching the sunrise — pretty, yet sunrise-after-
  incident is another familiar postcard.
- The crime-scene line won because its punchline is an
  accusation, not a symptom: it names a culprit, a victim and
  the evidence in one breath.

## Implementation

`main.py` holds the line as a constant, asserts it fits the
1–140 character gate, and writes it with a trailing newline to
`/output/entry.txt`. No input, no network, no randomness:
identical bytes on every run.
