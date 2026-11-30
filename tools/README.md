# pixel art generator

Every picture on the site and the GitHub profile is drawn by `art.py`, one pixel at a time.

To change something (a new book on the nightstand, a different tagline):

1. Edit the text in `art.py` (the `stack` list in `bookshelf()` holds the books).
2. Run `pip install pillow` once, then `python3 art.py`.
3. The SVGs are rewritten in `../assets/`. Copy the ones you changed into the profile repo's `assets/` folder too.
