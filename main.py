LINE = "Sorry, kid — you wrote 'pony' in crayon, the elf scanner read 'Sony,' and union rules forbid reindeer returns through chimneys."

assert 0 < len(LINE) < 140, len(LINE)
print(LINE)
try:
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
except OSError:
    pass
