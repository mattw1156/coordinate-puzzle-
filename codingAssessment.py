#0,0 is bottum left 
import requests
from bs4 import BeautifulSoup

def print_char_grid_from_gdoc(link):
    # 1) download the published google doc html
    r = requests.get(link, timeout=20)
    r.raise_for_status()
    soup = BeautifulSoup(r.text, "html.parser")

    # 2) Collect (x, y, char) from any table with the expected header
    points = []
    for tbl in soup.find_all("table"):
        rows = tbl.find_all("tr")
        if not rows:
            continue

        headers = [c.get_text(strip=True).lower() for c in rows[0].find_all(["th", "td"])]
        if headers != ["x-coordinate", "character", "y-coordinate"]:
            continue

        for tr in rows[1:]:
            tds = [c.get_text(strip=True) for c in tr.find_all("td")]
            if len(tds) != 3:
                continue
            try:
                x = int(tds[0])
                ch = tds[1] if tds[1] else " "
                y = int(tds[2])
            except ValueError:
                continue
            # If the cell contains multiple codepoints, take the first visible char
            points.append((x, y, ch[0]))

    if not points:
        print("(no coordinates found)")
        return

    # 3) Determine grid size (min is 0 per spec; grid can be arbitrarily large)
    max_x = max(x for x, _, _ in points)
    max_y = max(y for _, y, _ in points)

    # 4) Create grid filled with spaces
    grid = [[" "] * (max_x + 1) for _ in range(max_y + 1)]

    # 5) Place characters; y increases downward, x to the right
    for x, y, ch in points:
        grid[y][x] = ch

    # 6) Print the grid (use a fixed-width font to see the letters correctly)
    for y in reversed(range(len(grid))):
        print("".join(grid[y]))

# Example:
print_char_grid_from_gdoc("https://docs.google.com/document/d/e/2PACX-1vTMOmshQe8YvaRXi6gEPKKlsC6UpFJSMAk4mQjLm_u1gmHdVVTaeh7nBNFBRlui0sTZ-snGwZM4DBCT/pub")
