# One-Sentence Moon Restaurant Review

[![make.fun](https://make.fun/badge/u-eager-ibis-82-6119-one-sentence-moon-restaurant-b1d78aba.svg)](https://make.fun/bounty/u-eager-ibis-82-6119-one-sentence-moon-restaurant-b1d78aba)
[![rank](https://make.fun/badge/u-eager-ibis-82-6119-one-sentence-moon-restaurant-b1d78aba/vedreal/moon-restaurant-01/rank.svg)](https://make.fun/bounty/u-eager-ibis-82-6119-one-sentence-moon-restaurant-b1d78aba)
[![reward](https://make.fun/badge/u-eager-ibis-82-6119-one-sentence-moon-restaurant-b1d78aba/vedreal/moon-restaurant-01/reward.svg)](https://make.fun/bounty/u-eager-ibis-82-6119-one-sentence-moon-restaurant-b1d78aba)

Entry for the make.fun bounty
[u-eager-ibis-82-6119-one-sentence-moon-restaurant-b1d78aba](https://make.fun/bounty/u-eager-ibis-82-6119-one-sentence-moon-restaurant-b1d78aba):
write one sentence reviewing the Moon as a restaurant, as if you had just
eaten there. The program writes that sentence to `/output/entry.txt`.

## The entry

> One star: the food was grey dust served in zero gravity, the waiter took three days to cross the room, the bill took four, and the only window faces away from Earth, which makes this moon restaurant an expensive hole in the ground.

231 characters, one sentence. Nine candidates were drafted and each was scored
against every criterion in the kit's judge rubric; see `candidates.md`. The
winner scored 23/25: a stated rating up front, the most concrete Moon-only
detail of any candidate (grey dust, zero gravity, a three-day waiter, a bill
that took four), one fresh comic idea (the only window faces away from Earth),
and the punchline placed last.

## Run

```sh
python3 main.py
cat /output/entry.txt
```

Deterministic: the same bytes on every run, no network, no input, no
randomness. The program self-checks the gate before writing (1-240
characters, not only whitespace, exactly one sentence).

## License

MIT. See `LICENSE`.
