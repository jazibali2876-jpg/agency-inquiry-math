"""Calculate unit costs for a closed campaign cohort. Standard library only."""
from decimal import Decimal as D, ROUND_HALF_UP
import argparse


def calculate(spend, inquiries, qualified, wins, profit):
    """Amounts are dollars. Return exact ratios before display rounding."""
    spend, profit = D(str(spend)), D(str(profit))
    if any(not x.is_finite() or not 0 <= x <= 10**12 for x in (spend, profit)):
        raise ValueError("Use dollar amounts between zero and one trillion.")
    if any(type(x) is not int for x in (inquiries, qualified, wins)):
        raise ValueError("Use whole counts.")
    if not 0 <= wins <= qualified <= inquiries:
        raise ValueError("Require 0 <= wins <= qualified <= inquiries.")
    gross = profit * wins
    return {
        "Cost per inquiry": spend / inquiries if inquiries else None,
        "Cost per qualified inquiry": spend / qualified if qualified else None,
        "Break-even cost per qualified inquiry": gross / qualified if qualified else None,
        "Gross profit after campaign spend": gross - spend,
    }


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("spend", type=D)
    for name in ("inquiries", "qualified", "wins"):
        parser.add_argument(name, type=int)
    parser.add_argument("gross_profit_per_win", type=D)
    args = parser.parse_args()
    try:
        results = calculate(args.spend, args.inquiries, args.qualified, args.wins,
                            args.gross_profit_per_win)
    except ValueError as exc:
        parser.error(str(exc))
    for label, value in results.items():
        amount = "undefined" if value is None else f"${value.quantize(D('0.01'), rounding=ROUND_HALF_UP):,.2f}"
        print(f"{label}: {amount}")
