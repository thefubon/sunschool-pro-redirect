from pathlib import Path

# Serve the main site's public pages directly; other paths use the Pages 404 document.
routes = (
    "", "about", "programs", "team", "games", "play", "visit", "contacts",
    "games/count", "games/animals", "games/pairs",
)
output = Path("site")
template = Path("redirect.html").read_text(encoding="utf-8")

for route in routes:
    directory = output / route
    directory.mkdir(parents=True, exist_ok=True)
    destination = "https://sun-lilia.ru/" + (route + "/" if route else "")
    page = template.replace("{{destination}}", destination)
    (directory / "index.html").write_text(page, encoding="utf-8")

(output / "404.html").write_bytes((output / "index.html").read_bytes())
