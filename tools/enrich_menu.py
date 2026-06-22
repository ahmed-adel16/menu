#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Add item descriptions and sparse-page posters to menu HTML files."""

import re
import html
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

DESCRIPTIONS = {
    "Turkish Coffee": ("Traditional stovetop brew, rich and bold", "قهوة تركية تقليدية غنية ومركزة"),
    "Double Turkish Coffee": ("Extra-strong double serving", "حصة مزدوجة أقوى"),
    "Turkish Coffee with Spices": ("Turkish coffee with warm aromatic spices", "قهوة تركية مع بهارات عطرية"),
    "Double Turkish Coffee with Spices": ("Double spiced Turkish coffee", "قهوة تركية محوجة دبل"),
    "French Coffee": ("Smooth filtered coffee, light and balanced", "قهوة فرنساوي ناعمة ومتوازنة"),
    "Hazelnut Coffee": ("Coffee with rich hazelnut flavor", "قهوة بنكهة البندق"),
    "Nutella Coffee": ("Coffee blended with creamy Nutella", "قهوة مع نوتيلا كريمية"),
    "Espresso": ("Single shot of bold espresso", "شوت اسبريسو مركز"),
    "Double Espresso": ("Two shots for extra intensity", "شوتين اسبريسو للقوة"),
    "Cadbury Espresso": ("Espresso with Cadbury chocolate notes", "اسبريسو بنكهة كادبوري"),
    "American Coffee": ("Classic drip-style black coffee", "قهوة أمريكية كلاسيكية"),
    "Macchiato": ("Espresso marked with a touch of milk", "اسبريسو مع لمسة حليب"),
    "Double Macchiato": ("Double espresso with steamed milk", "ميكاتو دبل بالحليب"),
    "Nescafé": ("Instant coffee, hot and comforting", "نسكافيه ساخن ومريح"),
    "Flat White": ("Velvety microfoam over rich espresso", "اسبريسو مع رغوة حليب ناعمة"),
    "Cappuccino": ("Equal parts espresso, milk, and foam", "اسبريسو وحليب ورغوة متوازنة"),
    "Latte": ("Smooth espresso with steamed milk", "لاتيه ناعم بالحليب المبخر"),
    "Spanish Latte": ("Latte sweetened with condensed milk", "لاتيه بالحليب المكثف"),
    "Dark Mocha": ("Espresso with dark chocolate", "موكا بالشوكolata الداكنة"),
    "White Mocha": ("Espresso with white chocolate", "موكا بالشokolata البيضاء"),
    "Lotus Mocha": ("Mocha with Lotus biscuit flavor", "موكا بنكهة لوتس"),
    "Vitamin C": ("Warm citrus herbal infusion", "مشروب ساخن غني بفيتامين سي"),
    "Herbal Cocktail": ("Blend of soothing herbs and spices", "كوكتيل أعشاب مهدئة"),
    "Tea": ("Classic hot tea, your way", "شاي ساخن كلاسيكي"),
    "Green Tea": ("Light and refreshing green tea", "شاي أخضر منعش"),
    "Flavored Tea": ("Hot tea with your choice of flavor", "شاي ساخن بنكهات متنوعة"),
    "Zarda Tea Pot": ("Traditional pot of sweet zarda tea", "براد شاي زرده تقليدي"),
    "Hibiscus": ("Tart and ruby-red hibiscus drink", "كركديه منعش وحامض"),
    "Anise": ("Warm anise seed infusion", "ينسون ساخن عطري"),
    "Mint": ("Fresh mint herbal tea", "شاي نعناع طازج"),
    "Nut Sahlab": ("Creamy sahlab topped with mixed nuts", "سحلب كريمي مع مكسرات"),
    "Fruit Sahlab": ("Sahlab with fresh seasonal fruits", "سحلب مع فواكه طازجة"),
    "Nutella Sahlab": ("Warm sahlab with Nutella swirl", "سحلب مع نوتيلا"),
    "Lotus Sahlab": ("Sahlab with Lotus biscuit flavor", "سحلب بنكهة لوتس"),
    "Negresco Sahlab": ("House-special sahlab blend", "سحلب خاص نجرسكو"),
    "Hot Chocolate": ("Rich and warming chocolate drink", "شokolata ساخنة غنية"),
    "Nutella Hot Chocolate": ("Hot chocolate with Nutella", "هوت شوكليت بالنوتيلا"),
    "Marshmallow Hot Chocolate": ("Hot chocolate topped with marshmallow", "هوت شوكليت مع مارشميلو"),
    "Mango": ("Freshly squeezed mango juice", "عصير مانجو طازج"),
    "Strawberry": ("Sweet fresh strawberry juice", "عصير فراولة طازج"),
    "Guava": ("Tropical guava juice, pressed to order", "عصير جوافة استوائي"),
    "Banana Milk": ("Creamy banana blended with milk", "موز بالحليب كريمي"),
    "Lemon": ("Fresh lemon juice, sharp and bright", "عصير ليمون طازج"),
    "Lime Mint": ("Lime juice with fresh mint", "ليمون مع نعناع منعش"),
    "Orange": ("Fresh orange juice, squeezed daily", "عصير برتقال طازج"),
    "Kiwi": ("Tangy fresh kiwi juice", "عصير كيوي منعش"),
    "Watermelon": ("Cool and hydrating watermelon juice", "عصير بطيخ منعش"),
    "Dates": ("Naturally sweet date juice", "عصير بلح طبيعي"),
    "Prickly Pear": ("Refreshing cactus fruit juice", "عصير تين شوكي منعش"),
    "Avocado": ("Thick and creamy avocado juice", "عصير أفوكادو كريمي"),
    "Pineapple": ("Natural tree pineapple, extra sweet", "أناناس شجر طبيعي"),
    "Plain Yogurt": ("Classic creamy plain yogurt", "زبادي سادة كريمي"),
    "Honey Yogurt": ("Yogurt drizzled with natural honey", "زبادي مع عسل طبيعي"),
    "Fruit Yogurt Juice": ("Yogurt blended with mixed fruit juice", "زبادي فواكه بالعصير"),
    "Fruit Yogurt Chunks": ("Yogurt with fresh fruit pieces", "زبادي فواكه بقطع طازجة"),
    "Pepsi": ("Classic cola, served ice cold", "بيبسي باردة"),
    "7UP": ("Lemon-lime soda, crisp and refreshing", "سفن أب منعشة"),
    "Miranda Orange": ("Orange-flavored soda", "ميرندا برتقال"),
    "Miranda Apple": ("Apple-flavored soda", "ميرندا تفاح"),
    "Fayrouz": ("Apple malt beverage", "فيروز تفاح"),
    "Birell": ("Non-alcoholic malt drink", "بيرل خالية من الكحول"),
    "Schweppes Gold": ("Premium golden soda", "شويبس جولd"),
    "Red Bull": ("Energy drink for a quick boost", "مشروb طاقة ريد بول"),
    "Twink (Sparkling Water)": ("Sparkling tonic water", "مياه فوارة منعشة"),
}

SPARSE_POSTERS = {
    "soda-cocktails.html": ("cocktail-hero.jpg", "Sparkling & Refreshing", "منعش وغازي"),
    "ice-cream-cocktails.html": ("tropical-fruits.jpg", "Sweet & Creamy", "حلو وكريمي"),
    "yogurt.html": ("fresh-juice.jpg", "Fresh & Creamy", "طازج وكريمي"),
    "soda-drinks.html": ("cocktail-mix.jpg", "Ice Cold", "بارد ومنعش"),
}

ITEM_PATTERN = re.compile(
    r'(<div class="item-header"><span class="item-name-en">([^<]+)</span><span class="item-leader"></span><span class="item-price">\d+</span></div>)'
    r'(?!<span class="item-desc")(<span class="item-name-ar")'
)


def describe(name: str) -> tuple[str, str]:
    if name in DESCRIPTIONS:
        return DESCRIPTIONS[name]
    if name.endswith("Smoothie"):
        return ("Blended with ice for a smooth, refreshing drink", "مخفوق بالثلج منعش وناعم")
    if name.endswith("Milkshake"):
        return ("Thick, creamy and blended to perfection", "ميلك شيك كريمي وغني")
    if name.endswith("Yogurt"):
        return ("Creamy yogurt with natural flavor", "زبادي كريمي بنكهة طبيعية")
    if name.endswith("Mojito"):
        return ("Mint-fresh mocktail with a lively finish", "موهيتo منعش بالنعناع")
    return ("Freshly prepared at Negresco Café", "يُحضّر طازجاً في نجرسكو")


def add_descriptions(content: str) -> str:
    def repl(match: re.Match) -> str:
        name = match.group(2)
        en, ar = describe(name)
        block = (
            f'{match.group(1)}'
            f'<span class="item-desc">{html.escape(en)}</span>'
            f'<span class="item-desc-ar" lang="ar" dir="rtl">{html.escape(ar)}</span>'
            f"{match.group(3)}"
        )
        return block

    return ITEM_PATTERN.sub(repl, content)


def add_poster(content: str, image: str, title_en: str, title_ar: str) -> str:
    if "page-poster" in content:
        return content
    content = content.replace(
        'class="menu-page list-page"',
        'class="menu-page list-page list-page--sparse"',
    )
    poster = f"""
        <aside class="page-poster">
          <img src="images/{image}" alt="">
          <div class="page-poster-overlay">
            <span class="page-poster-en">{html.escape(title_en)}</span>
          </div>
        </aside>
"""
    return re.sub(
        r"        </div>\n      </main>",
        "        </div>\n" + poster + "      </main>",
        content,
        count=1,
    )


def main() -> None:
    for path in sorted(ROOT.glob("*.html")):
        if path.name in {"menu-full.html", "index.html"}:
            continue
        text = path.read_text(encoding="utf-8")
        text = add_descriptions(text)
        if path.name in SPARSE_POSTERS:
            img, en, ar = SPARSE_POSTERS[path.name]
            text = add_poster(text, img, en, ar)
        path.write_text(text, encoding="utf-8", newline="\n")
        print(f"Updated {path.name}")


if __name__ == "__main__":
    main()
