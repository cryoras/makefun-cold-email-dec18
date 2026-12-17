import os

# Five distinct subjects, a trigger-based opener with fill-in examples,
# one reply-one-word CTA, and a day-3 follow-up that adds rollout proof.
# Placeholders stay product-agnostic so any sales team can send it as-is.
TEXT = """SUBJECTS (pick one)
1. Saw [Company] [trigger]
2. Is [pain] costing [Company] deals?
3. How [peer] got [result]
4. Worth a 2-minute look, [Name]?
5. One idea for [Company]'s [team]

EMAIL
Hi [Name],
Saw [Company] [trigger: a hire, launch, post, or funding note from this week]. Teams at that stage usually lose hours to [pain], right when targets jump.
[Product] fixes that by [mechanism: what it does, in plain words], so your team can [outcome] without [old painful way]. [Peer] used it to [result with a number] in [timeframe].
Open to me sending a 2-minute example built for [Company]? Reply "send" and I will share it. No deck, and no call unless you ask.
[Your name]

FOLLOW-UP (day 3, same thread)
Hi [Name], one useful add: [peer] started with a single team, saw [result], then rolled it out. Want the same 2-minute example for [Company]? Reply "send" and it is yours. If the timing is off, reply "later" and I will close the loop.
[Your name]"""

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(TEXT + "\n")
