from PIL import Image, ImageDraw, ImageFont

# ============================
#  PNG TABLEAU COMPARATIF
# ============================

def save_table_as_png(results, filename="comparatif.png"):
    title = "TABLEAU COMPARATIF DES ALGORITHMES"

    header = ["Algorithme", "Noeuds explorés", "Longueur chemin", "Temps (ms)"]
    rows = [
        [r["algo"], str(r["nodes"]), str(r["length"]), f"{r['time']:.3f}"]
        for r in results
    ]

    try:
        font = ImageFont.truetype("arial.ttf", 22)
    except:
        font = ImageFont.load_default()

    padding = 20
    col_widths = [max(len(str(row[i])) for row in rows + [header]) * 15 for i in range(4)]
    table_width = sum(col_widths) + padding * 2 + 30
    table_height = (len(rows) + 4) * 40 + padding

    img = Image.new("RGB", (table_width, table_height), "white")
    draw = ImageDraw.Draw(img)

    draw.text((table_width//2 - len(title)*5, 20), title, fill="black", font=font)

    y = 80
    x = padding

    for i, col in enumerate(header):
        draw.text((x, y), col, fill="black", font=font)
        x += col_widths[i] + 10

    y += 40
    draw.line((padding, y, table_width - padding, y), fill="black", width=2)
    y += 20

    for row in rows:
        x = padding
        for i, col in enumerate(row):
            draw.text((x, y), col, fill="black", font=font)
            x += col_widths[i] + 10
        y += 40

    img.save(filename)
    print(f"Image générée : {filename}")


# ============================
#  PNG COMBINÉ LABYRINTHE
# ============================

def save_combined_png(labyrinthe, exploration, solution, filename="labyrinthe_combine.png"):
    text = (
        "=== LABYRINTHE ===\n" +
        labyrinthe +
        "\n\n=== EXPLORATION ===\n" +
        exploration +
        "\n\n=== SOLUTION ===\n" +
        solution
    )

    lines = text.split("\n")

    font_size = 18
    padding = 20
    width = max(len(line) for line in lines) * (font_size // 1) + padding * 2
    height = len(lines) * (font_size + 4) + padding * 2

    img = Image.new("RGB", (int(width), int(height)), "white")
    draw = ImageDraw.Draw(img)

    try:
        font = ImageFont.truetype("arial.ttf", font_size)
    except:
        font = ImageFont.load_default()

    y = padding
    for line in lines:
        draw.text((padding, y), line, fill="black", font=font)
        y += font_size + 4

    img.save(filename)
    print(f"Image combinée générée : {filename}")