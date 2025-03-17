import pathlib
import sys

# lets `python examples/example.py` run from a fresh clone, no install needed
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent))

from aadhaar import validate_aadhaar

result = validate_aadhaar('2341 2341 2346')
print(result)
