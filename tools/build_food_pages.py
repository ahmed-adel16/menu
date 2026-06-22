#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Generate desserts, umm ali, pancakes, waffles, extras menu pages."""

from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def item(en: str, ar: str, price: int | str, desc_en: str = "", desc_ar: str = "") -> str:
    if not desc_en:
        desc_en = "Freshly prepared at Negresco Café"
    if not desc_ar:
        desc_ar = "يُحضّر طازجاً في نجرسكو"
    return (
        f'<div class="menu-item"><div class="item-details">'
        f'<div class="item-header"><span class="item-name-en">{en}</span>'
        f'<span class="item-leader"></span><span class="item-price">{price}</span></div>'
        f'<span class="item-desc">{desc_en}</span>'
        f'<span class="item-desc-ar" lang="ar" dir="rtl">{desc_ar}</span>'
        f'<span class="item-name-ar" lang="ar" dir="rtl">{ar}</span></div></div>'
    )


def page(
    title_en: str,
    title_ar: str,
    page_num: int,
    total: int,
    prev_href: str,
    prev_label: str,
    next_href: str | None,
    next_label: str | None,
    hero_img: str,
    accent_img: str,
    sections: list[tuple[str, str, str, list[str]]],
    sparse: bool = False,
) -> str:
    nav_next = f' · <a href="{next_href}">{next_label} →</a>' if next_href else ""
    sparse_cls = " list-page--sparse" if sparse else ""
    cols_html = ""
    for thumb, sec_en, sec_ar, items in sections:
        cols_html += f"""
          <div class="menu-col">
            <section class="sub-section">
              <header class="sub-section-head">
                <img src="images/{thumb}" alt="" class="section-thumb">
                <div class="section-titles">
                  <h2 class="section-title-en">{sec_en}</h2>
                  <p class="section-title-ar" lang="ar" dir="rtl">{sec_ar}</p>
                </div>
              </header>
              <div class="section-items">
                {"".join(items)}
              </div>
            </section>
          </div>"""
    poster = ""
    if sparse:
        poster = """
        <aside class="page-poster">
          <img src="images/""" + hero_img + """" alt="">
          <div class="page-poster-overlay">
            <span class="page-poster-en">Made Fresh Daily</span>
          </div>
        </aside>"""
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta http-equiv="Content-Type" content="text/html; charset=UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>Negresco Café — {title_en}</title>
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=Cairo:wght@400;500;600;700&display=swap" rel="stylesheet">
  <link rel="stylesheet" href="css/style.css">
</head>
<body class="single-page">
  <nav class="page-nav"><a href="{prev_href}">← {prev_label}</a> · Page {page_num} of {total}{nav_next}</nav>
  <section class="menu-page list-page{sparse_cls}">
    <div class="page-inner">
      <header class="page-hero">
        <img src="images/{hero_img}" alt="" class="page-hero-img">
        <div class="page-hero-shade"></div>
        <div class="page-hero-text">
          <h1 class="menu-title-en">{title_en}</h1>
          <p class="menu-title-ar" lang="ar" dir="rtl">{title_ar}</p>
        </div>
        <img src="images/{accent_img}" alt="" class="page-hero-accent">
      </header>
      <main class="page-content">
        <div class="menu-sections menu-sections--cols">{cols_html}
        </div>{poster}
      </main>
      <footer class="page-footer">
        <div class="menu-footer-bar">
          <img src="logo/NegrescoCafeLogo.jpeg" alt="Negresco" class="menu-footer-logo">
          <span class="menu-footer-note">Prices in EGP</span>
          <span class="menu-page-num">{page_num:02d}</span>
        </div>
        <div class="vat-footer">
          <span class="vat-en">14% VAT will be added</span>
          <span class="vat-ar" lang="ar" dir="rtl">تضاف 14% ضريبة القيمة المضافة</span>
        </div>
      </footer>
    </div>
  </section>
</body>
</html>
"""


TOTAL = 18

DESSERTS = page(
    "Desserts", "حلويات", 14, TOTAL,
    "soda-drinks.html", "Soda Drinks", "umm-ali.html", "Umm Ali",
    "mocha-latte.jpg", "latte-art.jpg",
    [
        ("mocha-latte.jpg", "Classic Desserts", "حلويات كلاسيك", [
            item("Molten Cake", "مولتن كيك", 110, "Warm chocolate lava cake", "كيك شوكolata ساخn"),
            item("Cheesecake", "تشيز كيك", 110, "Creamy classic cheesecake", "تشيز كيك كريمي"),
            item("Red Velvet", "ريد فيلفيت", 100, "Soft red velvet slice", "ريد فيلفيت طري"),
            item("Chocolate Cake", "شوكليت كيك", 105, "Rich chocolate layer cake", "كيك شokolata غني"),
            item("Brownies", "براونيز", 100, "Fudgy chocolate brownies", "براونيز شokolata"),
            item("Despacito", "ديسباسيتo", 135, "House special dessert", "حلوى خاصة"),
            item("2 Scoops of Ice Cream", "٢ بولة ايس كريم", 75, "Two scoops, your choice", "بولتين آيس كريم"),
            item("3 Scoops of Ice Cream", "٣ بولة آيس كريم", 85, "Three scoops, your choice", "ثلاث بولات آيس كريم"),
        ]),
        ("latte-art.jpg", "Salads &amp; Cakes", "سلطات وتورت", [
            item("Fruit Salad", "فروت سلاط", 130, "Fresh seasonal fruit salad", "سلطة فواكه طازجة"),
            item("Cinnamon Bun", "سينابون", 105, "Sweet cinnamon roll", "سينابون بالقرفة"),
            item("Round Cake 30cm", "تورتة راوند ٣٠", 650, "30cm round celebration cake", "تورتة راوند 30 سم"),
            item("Round Cake with Picture", "تورتة راوند بصورة", 750, "30cm cake with custom photo", "تورتة راوند بصورة"),
            item("Red Velvet Cake", "تورتة ريد فيلفيت", 850, "Full red velvet cake", "تورتة ريد فيلفيت"),
            item("Fudge Cake", "تورتة فادج", 850, "Rich fudge celebration cake", "تورتة فادج"),
            item("Half Sheet Cake", "تورتة نص صاج", 850, "Half sheet party cake", "تورتة نص صاج"),
            item("Half Sheet Cake with Picture", "تورتة نص صاج بصورة", 999, "Half sheet with custom photo", "تورتة نص صاج بصورة"),
        ]),
    ],
)

UMM_ALI = page(
    "Umm Ali", "أم علي", 15, TOTAL,
    "desserts.html", "Desserts", "pancakes.html", "Pancakes",
    "sahlab.jpg", "hot-chocolate.jpg",
    [
        ("sahlab.jpg", "Classic", "كلاسيك", [
            item("Classic Umm Ali", "أم على كلاسيك", 100, "Traditional Egyptian dessert", "أم علي تقليدية"),
            item("Nut Umm Ali", "أم على مكسرات", 150, "Topped with mixed nuts", "أم علي بالمكسرات"),
            item("Fruit Umm Ali", "أم على فواكه", 150, "With fresh seasonal fruits", "أم علي بالفواكه"),
        ]),
        ("hot-chocolate.jpg", "Premium", "مميز", [
            item("Pistachio Umm Ali", "أم على بيستاشيو", 160, "With pistachio and cream", "أم علي بالبيستاشيو"),
            item("Kinder Umm Ali", "أم على كيندر", 160, "With Kinder chocolate", "أم علi بالكيندر"),
            item("Negresco Umm Ali", "أم على نجرسكو", 170, "House-special Umm Ali", "أم علi خاصة نجرسكو"),
        ]),
    ],
    sparse=True,
)

PANCAKES = page(
    "Pancakes", "بان كيك", 16, TOTAL,
    "umm-ali.html", "Umm Ali", "waffles.html", "Waffles",
    "latte-art.jpg", "mocha-latte.jpg",
    [
        ("latte-art.jpg", "Classic", "كلاسيك", [
            item("Classic Pancakes (10 pieces)", "بان كيك كلاسيك (١٠ قطع)", 75, "Ten fluffy classic pancakes", "١٠ قطع بان كيك"),
            item("White and Dark Pancakes", "بان كيك وايت اند دارك", 100, "White and dark chocolate", "شokolata بيضاء وداكنة"),
            item("Italian Nutella Pancakes", "بان كيك نوتيلا إيطالي", 110, "Italian-style Nutella", "نوتيلا إيطالي"),
            item("Lotus Pancakes", "بان كيك لوتس", 110, "With Lotus biscuit spread", "بنكهة لوتس"),
            item("Pistachio Pancakes", "بان كيك بيستاشيو", 115, "Topped with pistachio", "بالبيستاشيو"),
        ]),
        ("mocha-latte.jpg", "Special", "مميز", [
            item("Kinder Pancakes", "بان كيك كيندر", 115, "With Kinder chocolate", "بالكيندر"),
            item("Nutella Oreo Banana Pancakes", "بان كيك نوتيلا اوريو موز", 125, "Nutella, Oreo and banana", "نوتيلا اوريو موz"),
            item("Four Seasons Pancakes", "بان كيك فور سيزون", 125, "Four seasonal flavors", "أربع نكهات"),
            item("Negresco Pancakes", "بان كيك نجرسكو", 135, "House-special pancake stack", "بان كيك خاص نجرسكو"),
        ]),
    ],
)

WAFFLES = page(
    "Waffles", "وافل", 17, TOTAL,
    "pancakes.html", "Pancakes", "extras.html", "Extras",
    "latte-art.jpg", "cappuccino-art.jpg",
    [
        ("latte-art.jpg", "Classic Waffles", "وافل كلاسيك", [
            item("Chocolate Waffle", "وافل شوكليت", 105, "Crisp waffle with chocolate", "وافل بالشokolata"),
            item("Italian Nutella Waffle", "وافل نوتيلا إيطالي", 125, "Italian Nutella topping", "نوتيلا إيطالي"),
            item("White Chocolate Waffle", "وافل وايت شوكليت", 105, "White chocolate drizzle", "شokolata بيضاء"),
            item("Lotus Waffle", "وافل لوتس", 105, "Lotus biscuit flavor", "بنكهة لوتس"),
            item("Lotus Nutella Waffle", "وافل لوتس نوتيلا", 130, "Lotus and Nutella combo", "لوتس ونوتيلa"),
            item("Nutella Banana Waffle", "وافل نوتيلا موz", 135, "Nutella with fresh banana", "نوتيلا وموz"),
            item("White Oreo Waffle", "وافل وايت اوريو", 125, "White chocolate and Oreo", "وايت اوريو"),
        ]),
        ("cappuccino-art.jpg", "Premium Waffles", "وافل مميز", [
            item("Chocolate Lovers Waffle", "وافل شوكليت لافرز", 145, "For chocolate lovers", "لعشاق الشokolata"),
            item("Four Season Waffle", "وافل فور سيزون", 135, "Four seasonal toppings", "أربع فصول"),
            item("Pistachio Waffle", "وافل بيستاشيو", 145, "Rich pistachio topping", "بالبيستاشيو"),
            item("Kinder Waffle", "وافل كيندر", 160, "Kinder chocolate topping", "بالكيندر"),
            item("Negresco Waffle", "وافل نجرسكو", 180, "House-special waffle", "وافل خاص نجرسكو"),
            item("Fruit Waffle", "وافل فروت", 150, "Topped with fresh fruits", "بالفواكه الطازجة"),
        ]),
    ],
)

EXTRAS = page(
    "Extras", "إضافات", 18, TOTAL,
    "waffles.html", "Waffles", None, None,
    "coffee-cup.jpg", "coffee-beans.jpg",
    [
        ("coffee-cup.jpg", "Add-ons", "إضافات", [
            item("Boba", "بوبa", 30, "Chewy boba pearls", "بوبa"),
            item("Sauce", "صوص", 25, "Choice of sauce", "صوص"),
            item("Flavors", "نكهات", 25, "Extra flavor shot", "نكهات"),
            item("Milk", "لبن", 25, "Extra milk", "لبن"),
            item("Honey", "عسل", 25, "Natural honey drizzle", "عسل"),
            item("Ice Cream Scoop", "بولة ايس كريم", 25, "One scoop add-on", "بولة آيس كريم"),
        ]),
        ("coffee-beans.jpg", "Premium Add-ons", "إضافات مميزة", [
            item("Nutella", "نوتيلa", 40, "Nutella topping", "نوتيلa"),
            item("Lotus", "لوتس", 40, "Lotus spread", "لوتس"),
            item("Nuts", "مكسرات", 40, "Mixed nuts topping", "مكسرات"),
            item("Fruits", "فواكه", 40, "Fresh fruit topping", "فواكه"),
            item("Chocolate Chips", "شوكليت", 25, "Chocolate chips", "شوكolata"),
        ]),
    ],
    sparse=True,
)

for name, content in [
    ("desserts.html", DESSERTS),
    ("umm-ali.html", UMM_ALI),
    ("pancakes.html", PANCAKES),
    ("waffles.html", WAFFLES),
    ("extras.html", EXTRAS),
]:
    (ROOT / name).write_text(content, encoding="utf-8", newline="\n")
    print("Wrote", name)
