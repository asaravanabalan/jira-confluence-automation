- Use the `tools/compound_interest.py` script when a user asks for a numerical compound-interest calculation and provides the principal, annual rate, compounding frequency, and duration.
- Do not use the script to answer conceptual questions that do not require a calculated result.

## Inputs

- Invoke the script from the repository root with positional arguments in this order:
  `python tools\compound_interest.py <principal> <annual_rate_percent> <compounds_per_year> <years>`
- Pass the annual rate as a percentage, not a decimal fraction. For example, use `7.34` for 7.34%.
- Pass the compounding frequency as a positive integer: monthly is `12`, quarterly is `4`, and annually is `1`.
- Pass duration in years. For a duration given in years and months, convert it to years by adding `months / 12`; for example, 8 years and 7 months is approximately `8.5833333333`.
- If a required value or its units are unclear, ask the user rather than assuming.
- The script rejects non-finite values, negative principal or duration, non-positive compounding frequency, and rates that would make the periodic multiplier negative. Report input errors clearly; do not invent a result.

## Presenting Results

- Report both values from the script, labeled **Final amount** and **Interest earned**, retaining its two-decimal-place rounding.
- State the principal, annual rate, compounding frequency, and duration used so the result can be checked.
- The script formats results with a dollar sign; use it for dollar-denominated inputs and do not imply currency conversion.
- Do not imply that the result includes taxes, fees, contributions, or other assumptions not represented by the script.
