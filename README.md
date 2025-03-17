# Aadhaar number format and Verhoeff checksum validator

Catch mistyped Aadhaar numbers at the form, before an eKYC call is spent on them.

A twelve digit Aadhaar number carries a Verhoeff check digit, which catches every single-digit typo and almost every swap of neighbouring digits. Checking it in the browser or on the server takes microseconds and saves a failed verification request. It says nothing about whether the number was ever issued.

## Getting started

Needs Python 3.8 or newer and nothing else. From the repository folder:

```bash
cd aadhaar-number-validator-python
python -m unittest discover -s tests
```

## Example

```python
from aadhaar import validate_aadhaar

result = validate_aadhaar('2341 2341 2346')
print(result)
```

Result:

```json
{
  "valid": true,
  "reason": null,
  "masked": "XXXX XXXX 2346"
}
```

Or from the command line:

```bash
python -m aadhaar '2341 2341 2346'
```

## Under the hood

- Strips spaces and dashes, then requires exactly 12 digits.
- Rejects numbers that start with 0 or 1, which are not issued.
- Runs the Verhoeff check with the usual multiplication, permutation and inverse tables.
- Also exposes the Verhoeff routines on their own, plus a masking helper for logs (XXXX XXXX 1234).

## What it does not do

- A passing number is well formed, not issued. Confirming a real Aadhaar needs the official verification services.
- Storing and processing Aadhaar numbers is regulated in India. Mask them in logs and check what you are allowed to keep.

## Tests

There are no test dependencies. Run `python -m unittest discover -s tests`; the cases are data in `tests/cases.json`, so adding one is a few lines of JSON.

## Beyond this repo

For checks that go past the number, such as reading the card and matching its photo to a selfie, FaceOnLive offers ID document recognition and face recognition SDKs.

[FaceOnLive](https://faceonlive.com) · [GitHub](https://github.com/FaceOnLive)

## License

MIT, see [LICENSE](LICENSE).
