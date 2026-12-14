1.Data. Put the 4 posts in posts, a list of dicts with the keys title, category, published (bool) and image (None if the post has no photo yet).
2.Slugs. Write slugify(title) -> str. For example, "Tarta z czekoladą i solą" becomes "tarta-z-czekolada-i-sola". Convert the Polish letters with a dict, lowercase everything, turn spaces into -, and drop punctuation such as :. Don't use any libraries.
3.Card. Write render_card(post) -> str. A published post returns <a href="{slug}.html">…</a>. A post that's coming soon returns a <div> with · WKRÓTCE added to its label. Plain HTML is enough, with no styles.
4.Filtering. Write filter_posts(posts, category=None). It returns every post when category is None.
5.Stats. Write count_by_category(posts) -> dict, for example {"KAWA": 2, "KUCHNIA": 1, "MIASTA": 1}.
6.Output. Join the cards and save them to wpisy_generated.html with open(..., "w", encoding="utf-8"). Then open the file in your browser.