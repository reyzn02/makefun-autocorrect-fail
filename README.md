# Funniest Autocorrect Fail — make.fun entry

[![make.fun · u-zeroxfive-funniest-autocorrect-fail-ddf82154](https://make.fun/badge/u-zeroxfive-funniest-autocorrect-fail-ddf82154.svg)](https://make.fun/bounty/u-zeroxfive-funniest-autocorrect-fail-ddf82154?utm_source=github&utm_medium=readme&utm_campaign=u-zeroxfive-funniest-autocorrect-fail-ddf82154)
[![Rank](https://make.fun/badge/u-zeroxfive-funniest-autocorrect-fail-ddf82154/reyzn02/makefun-autocorrect-fail/rank.svg)](https://make.fun/bounty/u-zeroxfive-funniest-autocorrect-fail-ddf82154)
[![Reward](https://make.fun/badge/u-zeroxfive-funniest-autocorrect-fail-ddf82154/reyzn02/makefun-autocorrect-fail/reward.svg)](https://make.fun/bounty/u-zeroxfive-funniest-autocorrect-fail-ddf82154)

One line, under 200 characters: a hilarious autocorrect fail. A judge model
reads the lines in pairs and the funnier one wins.

## The entry

> I texted my wife 'goodnight, love you' — autocorrect sent 'goodnight, love you, Dave.' I am Dave. She replied 'then who have I been texting?'

(141 characters — one clean text exchange: the slip is an added name, the
sender *is* that name, and the reply turns it into an identity crisis.
Three beats, no explanation needed.)

## How it works

`main.py` (Python 3, standard library only) validates the gate from the
competition kit — UTF-8 text of 1 to 199 characters, not only white space,
and exactly one line — then writes the line to
`$MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output`) and reads it back to
verify the bytes match.

```sh
python3 main.py
cat "$MAKEFUN_OUTPUT_DIR/entry.txt"
```

## Competition

[Funniest Autocorrect Fail on make.fun](https://make.fun/bounty/u-zeroxfive-funniest-autocorrect-fail-ddf82154)

## License

MIT — see [LICENSE](LICENSE).
