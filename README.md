# What did a qualified inquiry cost?

A small offline calculator for agency owners comparing campaigns. Uses Python 3 and the standard library. No client records, sign-in or network calls required.

## Try a fictional campaign

    python math_tool.py 2400 40 12 3 1600

The inputs in order are campaign spend in dollars, unique inquiries, qualified inquiries, wins and average gross profit per win before campaign spend.

| Metric | Calculation | Result |
|---|---|---:|
| Cost per inquiry | $2,400 / 40 | $60 |
| Cost per qualified inquiry | $2,400 / 12 | $200 |
| Break-even cost per qualified inquiry | 3 x $1,600 / 12 | $400 |
| Gross profit after campaign spend | 3 x $1,600 minus $2,400 | $2,400 |

For a staffing firm selling recruiting services, count employer inquiries separately from job applications. For an insurance agency acquiring new accounts, separate quote requests from existing customer service requests. Classify each contact once and allow the same cohort time to close.

Try replacing 3 wins with 1. The campaign still costs $200 per qualified inquiry, but the break-even point falls to $133.33 and the campaign falls $800 short. Allow for overhead and desired profit before using any break-even figure as a spending limit. With no qualified inquiries, the unit cost is undefined.

Run tests with `python -m unittest`.

## Field worksheets

Use the [Agency Ascend browser calculators](https://www.agency-ascend.com/resources/agency-growth-planner#embed) for individual calculations. Before counting inquiries, check where the website sends them. The [insurance routing study](https://www.agency-ascend.com/resources/insurance-website-report) and [staffing routing study](https://www.agency-ascend.com/resources/staffing-website-report) include downloadable worksheets. The example above uses invented figures, independent of those studies.
