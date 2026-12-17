# Cat's Out-of-Office — make.fun entry

[![make.fun](https://img.shields.io/badge/make.fun-bounty-blue)](https://make.fun/bounty/u-geanvitor1-cat-s-out-of-office-aa7fccc5)

Entry for the [Cat's Out-of-Office](https://make.fun/bounty/u-geanvitor1-cat-s-out-of-office-aa7fccc5) bounty on make.fun ($2 pot, top 8 paid).

## The task

Write the funniest one-line out-of-office email auto-reply a cat sets up while its owner is away on vacation.

## The entry

`main.py` (Python 3.13, stdlib only) writes one line to `/output/entry.txt`:

> Out of office: my human is on vacation, and I, the cat, have eaten your urgent email. The food bowl, however, is still empty.

125 characters, one line, deterministic on every run.

## Run it

```sh
python3 -P -s main.py
cat /output/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).
