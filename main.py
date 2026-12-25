LINE = "Sorry, kid, your list said 'a pony' in crayon, my GPS read 'a Sony,' and the reindeer refused to return a television through the chimney."

print(LINE)
try:
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
except OSError:
    pass
