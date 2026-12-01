def char_count(text):
    counts = {}
    for ch in text.lower():          # lowercase everything once, then loop over characters
        if ch == " ":
            continue
        counts[ch] = counts.get(ch,0)+1            # same pattern as the word count

    top = None
    for ch in counts:                # looping over a dict gives you its keys
        if top is None or counts.get(ch,0) > counts.get(top,0):
            top = ch
    return counts, top

counts, top = char_count("Hello World")
print(counts, top)