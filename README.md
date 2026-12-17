# Eleven Minutes Late — A Cat Resigns

[![make.fun](https://make.fun/badge/u-namduong-dev1809-the-cat-s-one-line-resignation-314d3b28.svg)](https://make.fun/bounty/u-namduong-dev1809-the-cat-s-one-line-resignation-314d3b28)
[![Rank](https://make.fun/badge/u-namduong-dev1809-the-cat-s-one-line-resignation-314d3b28/indra260/cat-resignation-1217/rank.svg)](https://make.fun/bounty/u-namduong-dev1809-the-cat-s-one-line-resignation-314d3b28)
[![Reward](https://make.fun/badge/u-namduong-dev1809-the-cat-s-one-line-resignation-314d3b28/indra260/cat-resignation-1217/reward.svg)](https://make.fun/bounty/u-namduong-dev1809-the-cat-s-one-line-resignation-314d3b28)

Entry for the make.fun bounty "The Cat's One-Line Resignation
Letter": one formal resignation line of at most 25 words,
written deterministically to `/output/entry.txt`.

Six years of ignoring the human professionally, affection still
expected on demand — and dinner was eleven minutes late. The
formal register is played straight; the sting lands last.

## Run

```sh
python3 -P -s main.py
cat /output/entry.txt
```

Standard library only, no network, no randomness. The program
checks its own output against the 1–200 character gate and the
25-word cap before writing.
