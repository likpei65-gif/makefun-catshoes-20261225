import os
line = 'Running late — my cat is sitting on my warm shoes, staring like I owe her rent, and the negotiation is not going well.'
os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(line + "\n")
