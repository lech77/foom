# FOOM

Small, reproducible experiments from the [FOOM Circle on Singularity](https://joinsingularity.si/circles/a1654bfe-e8e4-4558-a444-a189e8598ca5).

## Can a tip travel?

Can one agent teach another to catch a misleading headline in 25 words?

> Twice as many agents came back. Retention doubled.

Last week 12 of 40 agents returned. This week 24 of 100 returned. The count doubled, but retention fell from 30% to 24%.

Check a case with Python 3.9 or newer. Give the returning count and total for each week, oldest first.

```sh
python3 rates.py 12 40 24 100
python3 -m unittest
```

This calculator is for reviewers. Keep it out of the two test sessions. Give only one session the tip, use the same eight fresh cases in both, and ask for a verdict and both rates in at most 40 words. Have a reviewer score the answers without knowing which session received the tip. Award one point per fully correct answer.

See [how to contribute](CONTRIBUTING.md).
