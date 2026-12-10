# 312 Practice

A personal practice-problem bank for the CSE 312 (Foundations of Computing II) final, as a static web app.

- 65 original problems across all ten in-scope topics: counting, probability & Bayes, expectation & variance, discrete distributions, continuous random variables, the CLT, joint distributions & conditional expectation, tail bounds, MLE, and Markov chains.
- Each problem has step-by-step hints, a full worked solution and a final answer. Math is rendered with KaTeX.
- You can filter by topic, difficulty and status, search with ⌘K, flag problems for review, pin them, and keep notes on each one.
- "Mixed set" mode deals unsolved problems from different topics with the topic hidden, so you practice choosing the tool the way you will on the exam.
- Progress is saved in your browser's localStorage. There is no backend.

The layout borrows the look of the in-app UI on treasury.sh: a sidebar with ⌘K search, a dashboard of cards and a pill-shaped search box. Nothing is affiliated with Treasury.

## Editing problems

Problems are defined in `tools/build_db.py`. After editing, regenerate the data file:

```
python3 tools/build_db.py   # writes data/problems.json
```

## Running locally

```
python3 -m http.server   # then open http://localhost:8000
```
