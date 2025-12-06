def load_rules(path):
    rules = []
    with open(path, "r") as f:
        text = f.read()

    chunks = text.split("\n\n")  

    for idx, chunk in enumerate(chunks):
        chunk = chunk.strip()
        if len(chunk) > 5:
            rules.append({
                "id": f"R-{idx+1}",
                "text": chunk
            })

    return rules
