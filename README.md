# Japanese Flash Cards

This is a flash card app I built with Python and Tkinter for learning Japanese words. It shows a Japanese word on a card, waits 3 seconds, then flips the card to reveal the English meaning.

I click the tick button if I knew the word, and the app removes it from my learning list and saves my progress to `words_to_learn.csv`. The cross button keeps the word in the list and moves to the next card. Words are loaded from a CSV file using Pandas.

The timed card flip using `window.after()` was the most interesting part to get working.

## How to run it

You need Python:

```
pip install pandas
python main.py
```

One honest note: the code loads its data and images from a `Flashy-main` folder path, and those files are not in this repo, so you will need to add `data/Japanese_words.csv` and the card/button images and adjust the paths before it runs.

Fuad Tafese — github.com/fuad-tafese-dev
