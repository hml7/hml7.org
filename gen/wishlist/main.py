products = []

with open("gen/wishlist/list.txt", "r", encoding="UTF-8") as f:
    lines = list(map(lambda l: l.strip(), filter(lambda l: l.strip() != "", f.readlines())))

    for i, v in enumerate(lines):
        if v.startswith("https"):
            continue

        if i + 1 >= len(lines):
            continue

        if not lines[i + 1].startswith("https"):
            continue
    
        product = {
            "name": v,
            "link": lines[i + 1]
        }

        products.append(product)

with open("wishlist/index.html", "r+", encoding="UTF-8") as f:
    content = f.read()
    list_start = content.find("<ul>")

    new_content = content[:list_start + 4:]
    for p in products:
        new_content += f"\n\t\t\t<li><a href=\"{p["link"]}\">{p["name"]}</a></li>"

    list_end = content.find("</ul>")
    new_content += "\n\t\t" + content[list_end::]

    f.seek(0)
    f.write(new_content)
    f.truncate()
