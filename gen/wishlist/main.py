products = []
categories = []

with open("gen/wishlist/list.txt", "r", encoding="UTF-8") as f:
    lines = list(map(lambda l: l.strip(), filter(lambda l: l.strip() != "", f.readlines())))

    for i, v in enumerate(lines):
        if v.startswith("https"):
            continue

        if i + 1 >= len(lines):
            continue

        if not lines[i + 1].startswith("https"):
            continue

        if v == v.lower():
            continue
    
        product = {
            "name": v,
            "link": lines[i + 1],
            "category": lines[i + 2]
        }
        
        if lines[i + 2] not in categories:
            categories.append(lines[i + 2])
        products.append(product)

with open("wishlist/index.html", "r+", encoding="UTF-8") as f:
    content = f.read()
    list_start = content.find("<article id=\"wishlist\">")

    new_content = content[:list_start + 25:]
    for c in categories:
        new_content += f"<section><article class='card'><header class='card-header'><h2>{c}</h2></header>"
        for p in products:
            if p["category"] == c:
                new_content  += f"<div class='card-content'><ul><li><a href='{p['link']}'>{p['name']}</a></li></ul></div>"
        new_content += f"</article></section>"

    list_end = content.find("</article> <!-- wishlist end -->")
    new_content += "\n\t\t" + content[list_end::]

    f.seek(0)
    f.write(new_content)
    f.truncate()
