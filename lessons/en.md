# How a fee changes a small transfer (English)

## Goal

Explain, with arithmetic, how a hypothetical on-chain fee affects either the sender's total cost or the amount left from a fixed budget. This is a paper-and-pencil exercise, not a guide for making a real transfer.

## Terms and assumptions

- A satoshi (sat) is the integer unit used in every result here.
- A virtual byte (vB) is the size unit in the example. The learner supplies a positive whole-number size.
- A fee rate is supplied in sat/vB as a nonnegative decimal. It is an invented practice input, not a current or recommended rate.
- Multiply size by rate, then round the **total fee up once** to the next whole sat. For example, `225 × 1.25 = 281.25`, so the fee is `282 sats`.
- A classroom transfer must leave at least 1 sat for the recipient. This is only a teaching convention; real network rules can be stricter.

## Two questions with the same fee

1. **Amount fixed:** The recipient is to get 10,000 sats. The sender pays the fee on top: `10,000 + 282 = 10,282 sats` total.
2. **Budget fixed:** The sender can spend 10,000 sats total. Deduct the fee: `10,000 − 282 = 9,718 sats` left for the recipient.

For a very small budget of 200 sats, `200 − 282 = −82`. There is no positive amount left. To cover the fee and leave 1 sat, the budget would need 283 sats, a shortfall of 83 sats.

## Try it

Use only invented numbers. Work out the fee and both cases before checking the answers.

A. Size 150 vB, rate 0.75 sat/vB, fixed received amount 500 sats. What is the sender's total?

B. Use the same size and rate with a fixed budget of 500 sats. How many sats remain?

C. Use the same size and rate with a fixed budget of 100 sats. How many additional sats would allow a 1-sat classroom transfer?

## Answer key

The common fee is `ceil(150 × 0.75) = ceil(112.5) = 113 sats`.

A. `500 + 113 = 613 sats` total sender cost.

B. `500 − 113 = 387 sats` remaining.

C. The minimum budget is `113 + 1 = 114 sats`; the shortfall is `114 − 100 = 14 sats`.

## Trainer discussion

Ask learners which number stays constant in each case: what the recipient gets, or what the sender spends? For smaller amounts, the same fee occupies a larger fraction of the sender's budget. The model omits real-world size estimation, change, dust limits, network policy, and changing fees, so it cannot predict a real result. Avoid using personal or donor data.
