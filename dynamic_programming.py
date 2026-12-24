hackathons = [
    ("Africa Deep Tech Challenge", 10, 16500),
    ("Atlassian Codegeist", 12, 120000),
    ("Avalon Vibe", 2, 500),
    ("Build With AI: Basics", 9, 2500),
    ("Cal Hacks", 9, 204408),
    ("CockroachDB × AWS Hackathon", 9, 8750),
    ("DevFest", 2, 5625),
    ("DiamondHacks", 4, 25710),
    ("DS+X Hackathon", 9, 7000),
    ("ETHGlobal Cannes", 4, 150000),
    ("ETHGlobal Lisbon", 7, 100000),
    ("ETHGlobal New York", 8, 175000),
    ("ETHGlobal Tokyo", 10, 75000),
    ("ETHPrague", 5, 40150),
    ("ForgeHacks December", 12, 29961),
    ("Forward: AI in Business", 9, 3000),
    ("Futura Hackathon", 6, 15000),
    ("HackIllinois", 2, 75000),
    ("HackOdisha", 12, 1620),
    ("HenHacks", 3, 1000),
    ("JacHacks a2Tech", 9, 9000),
    ("Junction", 11, 108200),
    ("Keywords AI Hackathon", 1, 2100),
    ("LA Hacks", 4, 24494),
    ("LotusHacks", 3, 9670),
    ("OpenAI Build Week", 7, 100000),
    ("PayPal AI Hackathon", 11, 67500),
    ("Reality Hack @ MIT", 1, 7000),
    ("ReverieHacks", 9, 1250),
    ("Stang Hacks", 1, 800),
    ("SuperAI NEXT Hackathon", 6, 200000),
    ("Susegad Sprint", 5, 850),
    ("Synchronicity S2.0", 5, 305),
    ("System Public Challenge", 11, 7500),
    ("UNIHACK", 3, 7000),
    ("VSLive! AI Hackathon", 7, 25000),
]

MONTHS = ["Январь","Февраль","Март","Апрель","Май","Июнь",
          "Июль","Август","Сентябрь","Октябрь","Ноябрь","Декабрь"]

best = {}
for name, month, prize in hackathons:
    if month not in best or prize > best[month][1]:
        best[month] = (name, prize)

dp = [0] * 13
for m in range(1, 13):
    dp[m] = dp[m-1] + (best[m][1] if m in best else 0)

print(f"Максимальный выигрыш: ${dp[12]:,}")
for m in range(1, 13):
    if m in best:
        name, prize = best[m]
        print(f"  {MONTHS[m-1]:10s} — {name:30s} ${prize:,}")
