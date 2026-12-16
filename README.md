# Personal Site

This site is meant to be my own webpage containing my thoughts on "wonders", which I come across.
At the same time it is also a project combining all of the aspects that I want to strengthen in my Python skills. So welcome to the product, or by-product of my Python learning trip.

## Features

- generates a posts page from Python data
- category pages with navigation
- HTML escaping of titles, Polish-friendly slugs

## How to run

Requires Python 3.10+.

```
python build_wpisy.py
```

Run build_wpisy.py to generate the site. Then open any of the generated pages.

wpisy_generated.html - take a look over all articles\
wpisy-kawa.html - articles with "kawa" category\
wpisy-kuchnia.html - articles with "kuchnia" category\
wpisy-miasta.html - articles with "miasta" category\

## Project structure

- `build_wpisy.py`: generates whole page
- `docs/`: contains helpful notes

## What I'm learning here

- Python basics: dicts, comprehensions, functions, type hints
- testing with assert
- Git: small commits, branches, merging
- debugging
- overall programming workflow

## Roadmap

- [ ] CSS styling
- [ ] Database (SQL)
- [ ] Django version of the blog