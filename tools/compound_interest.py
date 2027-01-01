import argparse
import math


def calculate_compound_interest(
    principal: float,
    annual_rate: float,
    compounds_per_year: int,
    years: float,
) -> tuple[float, float]:
    """Return the final amount and interest earned."""
    if not all(math.isfinite(value) for value in (principal, annual_rate, years)):
        raise ValueError("principal, annual rate, and years must be finite numbers")
    if principal < 0:
        raise ValueError("principal must be non-negative")
    if compounds_per_year <= 0:
        raise ValueError("compounds per year must be a positive integer")
    if years < 0:
        raise ValueError("years must be non-negative")

    periodic_multiplier = 1 + annual_rate / (100 * compounds_per_year)
    if periodic_multiplier < 0:
        raise ValueError("annual rate is too low for the compounding frequency")

    final_amount = principal * periodic_multiplier ** (compounds_per_year * years)
    return final_amount, final_amount - principal


def main() -> None:
    parser = argparse.ArgumentParser(description="Calculate compound interest.")
    parser.add_argument("principal", type=float, help="initial principal amount")
    parser.add_argument(
        "annual_rate",
        type=float,
        help="annual interest rate as a percentage (for example, 7.34 for 7.34%%)",
    )
    parser.add_argument(
        "compounds_per_year",
        type=int,
        help="number of compounding periods per year",
    )
    parser.add_argument("years", type=float, help="total investment time in years")
    args = parser.parse_args()

    try:
        final_amount, interest_earned = calculate_compound_interest(
            args.principal,
            args.annual_rate,
            args.compounds_per_year,
            args.years,
        )
    except ValueError as error:
        parser.error(str(error))

    print(f"Final amount: ${final_amount:,.2f}")
    print(f"Interest earned: ${interest_earned:,.2f}")


if __name__ == "__main__":
    main()
