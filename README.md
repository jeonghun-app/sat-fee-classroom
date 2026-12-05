# sat-fee-classroom

An offline, bilingual teaching kit for civil-society trainers explaining how a hypothetical Bitcoin on-chain fee changes a small transfer. The CLI performs arithmetic only. It has no network access, live data, address handling, or transaction creation. It does not recommend a fee rate.

## Run

Requires Python 3.9 or newer; no packages to install.

```sh
python3 sat_fee_classroom.py --vbytes 225 --rate 1.25 --amount-sats 10000
python3 sat_fee_classroom.py --vbytes 225 --rate 1.25 --budget-sats 10000
python3 -m unittest discover -s tests -v
```

Read [English lesson](lessons/en.md) or [한국어 수업 자료](lessons/ko.md). Every number in the lessons is invented for practice. Enter your own hypothetical virtual byte count and fee rate; neither the tool nor the lessons estimate current conditions.

## Model and limits

The formula is `fee_sats = ceil(vbytes × sat_per_vbyte)`. Decimal multiplication is exact for the entered rate; the fee is rounded **up once** to an integer satoshi. A fixed received amount costs that amount plus the fee. Under a fixed total budget, the fee is deducted and at least one satoshi must remain for the classroom transfer; otherwise the CLI reports the minimum shortfall and exits with code 2. Invalid input exits with argparse's code 2.

This deliberately simplified model excludes other outputs, change, dust limits, relay or mining policy, and fee variation. Virtual bytes are supplied by the learner, not estimated here. Its result cannot determine whether a real transfer is feasible or likely to confirm. Do not enter personal or donor data.

## License

MIT. See [LICENSE](LICENSE). Contributors are listed neutrally; this project does not represent an employer or an organization.
