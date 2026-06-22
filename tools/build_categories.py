#!/usr/bin/env python3
"""Generate categories.html and patch category pages with back navigation."""

from __future__ import annotations

import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

GROUPS: list[tuple[str, str, list[tuple[str, str, str]]]] = [
    (
        "Coffee & Hot",
        "قهوة ومشروبات ساخنة",
        [
            ("coffee.html", "Coffee Drinks", "مشروبات القهوة"),
            ("hot-drinks.html", "Hot Drinks", "مشروبات ساخنة"),
            ("iced-drinks.html", "Iced Drinks", "مشروبات مثلجة"),
        ],
    ),
    (
        "Fresh & Blended",
        "عصائر ومخفوقات",
        [
            ("fresh-juices.html", "Fresh Juices", "عصائر فواكه"),
            ("smoothies.html", "Smoothies", "سموزي"),
            ("milkshakes.html", "Milkshakes", "ميلك شيك"),
            ("yogurt.html", "Yogurt", "زبادي"),
        ],
    ),
    (
        "Cocktails",
        "كوكتيلات",
        [
            ("fresh-cocktails.html", "Fresh Cocktail", "كوكتيل فريش"),
            ("fresh-mojitos.html", "Mojito", "موهيتو"),
            ("soda-cocktails.html", "Soda Cocktail", "كوكتيل الصودا"),
            ("ice-cream-cocktails.html", "Ice Cream Cocktail", "كوكتيل آيس كريم"),
        ],
    ),
    (
        "Soda",
        "مشروبات غازية",
        [("soda-drinks.html", "Soda Drinks", "مشروبات غازية")],
    ),
    (
        "Desserts & Food",
        "حلويات ومأكولات",
        [
            ("desserts.html", "Desserts", "حلويات"),
            ("umm-ali.html", "Umm Ali", "أم علي"),
            ("pancakes.html", "Pancakes", "بان كيك"),
            ("waffles.html", "Waffles", "وافل"),
        ],
    ),
    (
        "Extras",
        "إضافات",
        [("extras.html", "Extras", "إضافات")],
    ),
]

THUMB_RE = re.compile(r'<img src="([^"]+)"[^>]*class="section-thumb"')
POSTER_RE = re.compile(r'<aside class="page-poster">\s*\n\s*<img src="([^"]+)"')
HERO_RE = re.compile(r'(<img src=")([^"]+)(" alt="" class="page-hero-img">)')
TITLE_RE = re.compile(r'<h1 class="menu-title-en">([^<]+)</h1>')

# Exact menu-title-en → best matching image in images/
TITLE_TO_IMAGE: dict[str, str] = {
    "Coffee Drinks": "images/turkish-coffee.jpg",
    "Hot Drinks": "images/hot-drinks-hero.jpg",
    "Iced Drinks": "images/latte-art.jpg",
    "Fresh Juices": "images/fruit-juice-hero.jpg",
    "Smoothies": "images/tropical-fruits.jpg",
    "Milkshakes": "images/mocha-latte.jpg",
    "Yogurt": "images/fresh-juice.jpg",
    "Fresh Cocktail": "images/cocktail-hero.jpg",
    "Mojito": "images/cocktail-mix.jpg",
    "Soda Cocktail": "images/soda-mix.jpg",
    "Ice Cream Cocktail": "images/ice-cream.jpg",
    "Soda Drinks": "images/soda-pour.jpg",
    "Desserts": "images/desserts-cakes.jpg",
    "Umm Ali": "images/umm-ali.webp",
    "Pancakes": "images/pancakes.jpg",
    "Waffles": "images/waffles.jpg",
    "Extras": "images/chocolate-sauces.jpg",
}

# Filename keywords when searching images/ by category name
TITLE_KEYWORDS: dict[str, list[str]] = {
    "Coffee Drinks": ["turkish-coffee", "pour-over", "espresso-shot", "coffee-cup"],
    "Hot Drinks": ["hot-drinks-hero", "hot-chocolate", "herbal-tea"],
    "Iced Drinks": ["latte-art", "coffee-pour", "cappuccino-art"],
    "Fresh Juices": ["fruit-juice-hero", "fresh-juice", "tropical-fruits"],
    "Smoothies": ["tropical-fruits", "fresh-juice", "fruit-juice"],
    "Milkshakes": ["mocha-latte", "latte-art"],
    "Yogurt": ["fresh-juice", "tropical-fruits"],
    "Fresh Cocktail": ["cocktail-hero", "cocktail-mix", "tropical-fruits"],
    "Mojito": ["cocktail-mix", "tropical-fruits", "fresh-juice"],
    "Soda Cocktail": ["soda-mix", "cocktail-mix", "cocktail-hero"],
    "Ice Cream Cocktail": ["ice-cream", "mocha-latte"],
    "Soda Drinks": ["soda-pour", "cocktail-mix"],
    "Desserts": ["desserts-cakes", "chocolate-cake", "hot-chocolate"],
    "Umm Ali": ["umm-ali", "sahlab"],
    "Pancakes": ["pancakes", "hero-cafe"],
    "Waffles": ["waffles", "hot-chocolate"],
    "Extras": ["chocolate-sauces", "coffee-cup"],
}
PRINT_SECTION_RE = re.compile(
    r'  <section class="menu-page categories-print-page">.*?</section>\n\n',
    re.DOTALL,
)


def _image_exists(rel: str) -> bool:
    return (ROOT / rel).exists()


def find_image_by_title(title_en: str) -> str:
    """Pick image by exact category name, then filename keyword search."""
    if title_en in TITLE_TO_IMAGE and _image_exists(TITLE_TO_IMAGE[title_en]):
        return TITLE_TO_IMAGE[title_en]

    keywords = TITLE_KEYWORDS.get(title_en, [])
    images_dir = ROOT / "images"
    if not images_dir.exists():
        return "images/hero-cafe.jpg"

    for keyword in keywords:
        for path in sorted(images_dir.glob("*.jpg")):
            if keyword in path.stem:
                return f"images/{path.name}"

    title_lower = title_en.lower()
    for path in sorted(images_dir.glob("*.jpg")):
        stem = path.stem.lower().replace("-", " ")
        if any(word in stem for word in title_lower.split() if len(word) > 3):
            return f"images/{path.name}"

    return "images/hero-cafe.jpg"


def image_for(href: str, title_en: str) -> str:
    path = ROOT / href
    if path.exists():
        text = path.read_text(encoding="utf-8")
        title_match = TITLE_RE.search(text)
        if title_match:
            title_en = title_match.group(1).strip()

    img = find_image_by_title(title_en)
    if _image_exists(img):
        return img

    if path.exists():
        text = path.read_text(encoding="utf-8")
        hero = re.search(r'<img src="([^"]+)"[^>]*class="page-hero-img"', text)
        if hero and _image_exists(hero.group(1)):
            return hero.group(1)

    return "images/hero-cafe.jpg"


def sync_category_heroes() -> None:
    """Keep each category page hero in sync with its card image."""
    for _, _, items in GROUPS:
        for href, en, _ar in items:
            path = ROOT / href
            if not path.exists():
                continue
            img = image_for(href, en)
            text = path.read_text(encoding="utf-8")
            new_text, n = HERO_RE.subn(rf"\1{img}\3", text, count=1)
            if n:
                path.write_text(new_text, encoding="utf-8")
                print(f"  {en}: {img}")


def all_categories() -> list[tuple[str, str, str, str]]:
    return [
        (href, en, ar, image_for(href, en))
        for _, _, items in GROUPS
        for href, en, ar in items
    ]


def hub_card_html(href: str, en: str, ar: str, img: str) -> str:
    return f"""          <a class="category-card" href="{href}" aria-label="{en}">
            <img class="category-card-photo" src="{img}" alt="" loading="lazy" aria-hidden="true">
            <span class="category-card-scrim" aria-hidden="true"></span>
            <span class="category-card-hit" aria-hidden="true"></span>
            <span class="category-card-inner">
              <span class="category-card-text">
                <span class="category-card-en">{en}</span>
                <span class="category-card-ar" lang="ar" dir="rtl">{ar}</span>
              </span>
              <span class="category-card-go" aria-hidden="true">→</span>
            </span>
          </a>
"""


def print_card_html(href: str, en: str, ar: str, img: str) -> str:
    return f"""        <a class="category-card category-card--print" href="{href}">
          <span class="category-card-bg" style="background-image: url('{img}');"></span>
          <span class="category-card-shade"></span>
          <span class="category-card-text">
            <span class="category-card-en">{en}</span>
            <span class="category-card-ar" lang="ar" dir="rtl">{ar}</span>
          </span>
        </a>
"""


def group_html(en: str, ar: str, items: list[tuple[str, str, str]]) -> str:
    cards = "\n".join(
        hub_card_html(h, e, a, image_for(h, e)) for h, e, a in items
    )
    return f"""    <section class="category-group">
      <h2 class="category-group-title">
        <span class="category-group-en">{en}</span>
        <span class="category-group-ar" lang="ar" dir="rtl">{ar}</span>
      </h2>
      <div class="category-group-cards">
{cards}
      </div>
    </section>
"""


def build_categories_page() -> str:
    groups = "\n".join(group_html(en, ar, items) for en, ar, items in GROUPS)
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta http-equiv="Content-Type" content="text/html; charset=UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>Negresco Café — Menu Categories</title>
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=Abril+Fatface&family=Cairo:wght@400;600;700&family=Libre+Baskerville:ital,wght@0,600;0,700;1,400&family=Outfit:wght@400;600&display=swap" rel="stylesheet">
  <link rel="stylesheet" href="css/style.css">
</head>
<body class="categories-hub">
  <header class="categories-header">
    <img src="logo/square_logo.jpg" alt="Negresco Café" class="categories-logo">
    <h1 class="categories-title">Our Menu</h1>
    <p class="categories-subtitle" lang="ar" dir="rtl">قائمة الطعام — اختر القسم</p>
  </header>
  <main class="categories-main">
{groups}
  </main>
  <footer class="categories-footer">
    <a href="index.html" class="categories-cover-link">← Cover page</a>
    <span class="vat-en">14% VAT will be added</span>
  </footer>
  <script src="js/ambient-steam.js"></script>
</body>
</html>
"""


def categories_print_section() -> str:
    cards = "\n".join(print_card_html(h, en, ar, img) for h, en, ar, img in all_categories())
    return f"""  <section class="menu-page categories-print-page">
    <div class="page-inner">
      <header class="categories-print-head">
        <h1 class="categories-title">Our Menu</h1>
        <p class="categories-subtitle" lang="ar" dir="rtl">قائمة الطعام</p>
      </header>
      <div class="categories-grid categories-grid--print">
{cards}
      </div>
    </div>
  </section>

"""


def patch_menu_full() -> None:
    path = ROOT / "menu-full.html"
    text = path.read_text(encoding="utf-8")
    section = categories_print_section()
    if PRINT_SECTION_RE.search(text):
        text = PRINT_SECTION_RE.sub(section, text, count=1)
    path.write_text(text, encoding="utf-8")
    print("Patched menu-full.html")


def main() -> None:
    print("Syncing category page heroes...")
    sync_category_heroes()
    (ROOT / "categories.html").write_text(build_categories_page(), encoding="utf-8")
    print("Wrote categories.html")
    patch_menu_full()


if __name__ == "__main__":
    main()
