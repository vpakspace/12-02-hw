"""Generate screenshots of SQL query results for homework."""
import subprocess
import textwrap
from PIL import Image, ImageDraw, ImageFont

QUERIES = {
    "task1": {
        "title": "Задание 1 — Районы на K...a без пробелов",
        "sql": """SELECT DISTINCT district
FROM address
WHERE district LIKE 'K%a'
  AND district NOT LIKE '% %';"""
    },
    "task2": {
        "title": "Задание 2 — Платежи 15-18 июня 2005, сумма > 10",
        "sql": """SELECT payment_id, customer_id, staff_id, rental_id, amount, payment_date
FROM payment
WHERE payment_date BETWEEN '2005-06-15 00:00:00' AND '2005-06-18 23:59:59'
  AND amount > 10.00;"""
    },
    "task3": {
        "title": "Задание 3 — Последние 5 аренд",
        "sql": """SELECT rental_id, rental_date, inventory_id, customer_id, return_date, staff_id
FROM rental
ORDER BY rental_date DESC
LIMIT 5;"""
    },
    "task4": {
        "title": "Задание 4 — Активные покупатели Kelly/Willie",
        "sql": """SELECT customer_id,
       REPLACE(LOWER(first_name), 'll', 'pp') AS first_name,
       LOWER(last_name) AS last_name,
       email, active
FROM customer
WHERE active = 1
  AND (first_name = 'Kelly' OR first_name = 'Willie');"""
    },
    "task5": {
        "title": "Задание 5* — Email: split на username и domain",
        "sql": """SELECT customer_id,
       SUBSTRING_INDEX(email, '@', 1) AS email_username,
       SUBSTRING_INDEX(email, '@', -1) AS email_domain
FROM customer
LIMIT 10;"""
    },
    "task6": {
        "title": "Задание 6* — Email: split + первая буква заглавная",
        "sql": """SELECT customer_id,
       CONCAT(UPPER(LEFT(SUBSTRING_INDEX(email, '@', 1), 1)),
              LOWER(SUBSTRING(SUBSTRING_INDEX(email, '@', 1), 2))) AS email_username,
       CONCAT(UPPER(LEFT(SUBSTRING_INDEX(email, '@', -1), 1)),
              LOWER(SUBSTRING(SUBSTRING_INDEX(email, '@', -1), 2))) AS email_domain
FROM customer
LIMIT 10;"""
    },
}

BG_COLOR = (30, 30, 30)
TEXT_COLOR = (220, 220, 220)
SQL_COLOR = (130, 200, 255)
TITLE_COLOR = (255, 200, 80)
BORDER_COLOR = (80, 80, 80)


def run_query(sql):
    cmd = ["docker", "exec", "mysql-hw", "mysql", "-uroot", "-pnetology",
           "sakila", "-e", sql]
    result = subprocess.run(cmd, capture_output=True)
    return result.stdout.decode('utf-8', errors='replace').strip()


def render_screenshot(title, sql, output, filename):
    try:
        font = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf", 14)
        font_title = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf", 16)
    except OSError:
        font = ImageFont.load_default()
        font_title = font

    padding = 20
    line_height = 20

    sql_lines = ["mysql> " + sql.split('\n')[0]] + ["    " + l for l in sql.split('\n')[1:]]
    output_lines = output.split('\n')
    all_lines = sql_lines + [""] + output_lines + ["", f"{len(output_lines)-1} rows in set"]

    width = max(font.getlength(line) for line in all_lines) + padding * 2 + 20
    width = max(int(width), 600)
    height = padding * 2 + line_height * (len(all_lines) + 2) + 10

    img = Image.new('RGB', (width, height), BG_COLOR)
    draw = ImageDraw.Draw(img)

    # Title
    draw.text((padding, padding), title, fill=TITLE_COLOR, font=font_title)
    y = padding + line_height + 10

    # Separator
    draw.line([(padding, y), (width - padding, y)], fill=BORDER_COLOR, width=1)
    y += 8

    # SQL
    for line in sql_lines:
        draw.text((padding, y), line, fill=SQL_COLOR, font=font)
        y += line_height

    y += 5
    draw.line([(padding, y), (width - padding, y)], fill=BORDER_COLOR, width=1)
    y += 8

    # Output
    for line in output_lines:
        draw.text((padding, y), line, fill=TEXT_COLOR, font=font)
        y += line_height

    y += 5
    row_count = len(output_lines) - 1
    draw.text((padding, y), f"{row_count} row(s) in set", fill=(120, 180, 120), font=font)

    img.save(filename, quality=95)
    print(f"  Saved: {filename}")


for name, q in QUERIES.items():
    print(f"Processing {name}...")
    output = run_query(q["sql"])
    render_screenshot(q["title"], q["sql"], output, f"img/{name}.png")

print("Done!")
