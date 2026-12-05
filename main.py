from pathlib import Path


apology = "Sorry I said checkout was fixed. I corrected ‘paymant declined’ and thought the red squiggle was the outage."
Path("/output/entry.txt").write_text(apology, encoding="utf-8")
