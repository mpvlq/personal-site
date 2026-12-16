import html

POLISH_TO_LATIN_LETTERS = {
    "ą": "a",
    "ć": "c",
    "ę": "e",
    "ł": "l",
    "ń": "n",
    "ó": "o",
    "ś": "s",
    "ź": "z",
    "ż": "z",
}


posts = [
    {
        "title": "V60 na spokojny poranek",
        "category": "kawa",
        "published": False,
        "image": None,
        "slug": "v60-na-spokojny-poranek",
    },
    {
        "title": "Tarta z czekoladą i solą",
        "category": "kuchnia",
        "published": True,
        "image": None,
        "slug": "tarta",
    },
    {
        "title": "Toledo: co zobaczyć w mieście trzech kultur",
        "category": "miasta",
        "published": True,
        "image": "images/toledo.jpg",
        "slug": "toledo",
    },
    {
        "title": "Jak czytać etykietę ziaren",
        "category": "kawa",
        "published": False,
        "image": None,
        "slug": "jak-czytac-etykiete-ziaren",
    },
]

categories = ["Kawa", "Kuchnia", "Miasta"]


def slugify(title: str) -> str:
    """Return a dict mapping each category to its number of posts."""
    slug = ""

    for char in title.lower():
        if char in POLISH_TO_LATIN_LETTERS:
            slug += POLISH_TO_LATIN_LETTERS[char]
        elif char.isalnum():
            slug += char
        elif char in " -":
            slug += " "

    slug = "-".join(slug.split())

    return slug


def render_card(post: dict) -> str:
    if not post["published"]:
        label = html.escape(post["category"].upper() + " · WKRÓTCE")
    else:
        label = html.escape(post["category"].upper())
    title = post["title"]
    safe_title = html.escape(title)
    if post["image"]:
        image_html = f'<img src="{post["image"]}" alt="">'
    else:
        image_html = ""
    slug = post.get("slug") or slugify(title)

    inner = f"{image_html}<span>{label}</span> <span>{safe_title}</span>"

    if post["published"]:
        return f'<a href="{slug}.html">{inner}</a>'
    return f"<div>{inner}</div>"


def filter_posts(posts: list[dict], category: str | None = None) -> list[dict]:
    return [post for post in posts if category is None or post["category"] == category]


def count_by_category(posts: list[dict]) -> dict[str, int]:
    """Return a dict counting each category items."""
    categories_count = {}
    for post in posts:
        category = post["category"]
        categories_count[category] = categories_count.get(category, 0) + 1
    return categories_count


def build_page(posts: list[dict]) -> str:
    cards_joined = "\n".join(render_card(post) for post in posts)
    count = count_by_category(posts)
    stats = " · ".join(f"{category}: {amount}" for category, amount in count.items())

    return f"""<!DOCTYPE html>
<html lang="pl">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Wpisy</title>
</head>
<body>
{build_nav(categories)}
<h1>Wpisy</h1>
{cards_joined}
<p>{stats}</p>
</body>
</html>"""


def build_nav(categories: list[str]) -> str:
    category_links = "\n".join(f"<a href='wpisy-{category.lower()}.html'>{category}</a>" for category in categories)
    return f"""<nav>
<a href="wpisy_generated.html">Wszystkie</a>
{category_links}    
</nav>"""

print(build_nav(categories))


def run_tests() -> None:
    render_card_expected_0 = '<div><span>KAWA · WKRÓTCE</span> <span>V60 na spokojny poranek</span></div>'
    render_card_expected_1 = '<a href="tarta.html"><span>KUCHNIA</span> <span>Tarta z czekoladą i solą</span></a>'
    render_card_expected_2 = '<a href="toledo.html"><img src="images/toledo.jpg" alt=""><span>MIASTA</span> <span>Toledo: co zobaczyć w mieście trzech kultur</span></a>'
    render_card_expected_3 = '<div><span>KAWA · WKRÓTCE</span> <span>Jak czytać etykietę ziaren</span></div>'

    filter_posts_expected_0 = 4
    filter_posts_expected_1 = 2
    filter_posts_expected_2 = []

    count_by_category_expected_0 = {"kawa": 2, "kuchnia": 1, "miasta": 1}

    build_nav_expected_0 = ""

    test_posts = [
        {
            "title": "Kawa <b>mocna</b> & tania",
            "category": "kawa",
            "published": False,
            "image": None,
            "slug": "kawa-mocna-&-tania",
        },
        {
            "title": "Kawa mocna i tania",
            "category": "kawa",
            "published": True,
            "image": None,
            "slug": None,
        },
        {
            "title": "Kawa mocna i tania",
            "category": "kawa",
            "published": True,
            "image": None,
        },
    ]

    assert slugify("Tarta z czekoladą i solą") == "tarta-z-czekolada-i-sola"
    assert slugify("Toledo: co zobaczyć w mieście trzech kultur") == "toledo-co-zobaczyc-w-miescie-trzech-kultur"
    assert slugify("Łódź") == "lodz"
    assert render_card(posts[0]) == render_card_expected_0
    assert render_card(posts[1]) == render_card_expected_1
    assert render_card(posts[2]) == render_card_expected_2
    assert render_card(posts[3]) == render_card_expected_3
    assert "<span>Kawa &lt;b&gt;mocna&lt;/b&gt; &amp; tania</span>" in render_card(test_posts[0])
    assert 'href="kawa-mocna-i-tania.html"' in render_card(test_posts[1])
    assert 'href="kawa-mocna-i-tania.html"' in render_card(test_posts[2])
    assert len(filter_posts(posts, None)) == filter_posts_expected_0
    assert len(filter_posts(posts, "kawa")) == filter_posts_expected_1
    assert filter_posts(posts, "sport") == filter_posts_expected_2
    assert filter_posts(posts) is not posts
    assert count_by_category(posts) == count_by_category_expected_0
    assert count_by_category([]) == {}
    assert build_page(posts).startswith("<!DOCTYPE html>")
    assert all(html.escape(p["title"]) in build_page(posts) for p in posts)


if __name__ == "__main__":
    run_tests()
    with open("wpisy_generated.html", "w", encoding="utf-8") as f:
        f.write(build_page(posts))