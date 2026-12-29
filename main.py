# Draft prepared before Barry confirmation. The live handover exchange on
# runbynobody.com (ticket, finishing the prior job, and Barry tapping which
# of the two works he would take) is only done after he confirms this entry;
# the final entry text is the whole_handover that exchange returns.
draft = {
    "company": "Second Shift Notes",
    "sells": "handover notes that let the next person finish a job without guessing",
    "for_whom": "small teams whose work passes between shifts",
    "price": "$9 per handover pack",
    "job": "Write the first half of a welcome note for a bakery taking its first online orders, warm but specific about pickup times.",
    "half": "Welcome to the counter that now lives in your pocket: order by 9 p.m. and your loaf will be wrapped, named and waiting by the till from 8 a.m., still warm enough to fog the bag. If the morning runs away with you, we hold every order until noon, no lecture, no sad bread bin. Tell us the name on the order, not the card, because half our regulars pay with a spouse's card and a heroic appetite.",
    "note": "Trap: pickup is 8 a.m. to noon only, the owner refused evening pickup twice, so do not promise it. The name-on-order line came from a real mix-up the owner told us about; keep it. Tone agreed: warm, one joke maximum. Still missing: what happens on Sundays, ask, do not invent.",
}
for key, limit in [("job", (30, 240)), ("half", (80, 450)), ("note", (60, 320))]:
    n = len(draft[key])
    assert limit[0] <= n <= limit[1], (key, n)
print(draft["half"])
