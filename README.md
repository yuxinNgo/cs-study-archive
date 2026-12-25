# cs-study-archive

Computer science utilities, rental deposit escrow helpers, and unit tests in Python.

## Repository Structure

```text
cs-study-archive/
├── src/         # Core utility functions (20 modules)
├── modules/     # Domain helper modules (58 files)
├── exercises/   # Additional practice scripts (16 files)
├── notes/       # Study notes
└── tests/       # Unit test suites (59 test files)
```

## Key Modules

- `deposit_split`: splits deposit amounts with basis-point fee rounding.
- `notice_period`: checks refund eligibility against notice window thresholds.
- `penalty_calc`: computes late-payment penalties from daily rates.
- `lease_guard`: validates lease duration month ranges.

## Requirements

- Python 3.10+ (standard library only, no external dependencies required)

## Running Tests

```bash
python -m unittest discover -s tests
```

## Notes

- Total commits on `main`: **168**
- Commit style follows [Conventional Commits](https://www.conventionalcommits.org/).
