
from pathlib import Path
from soextract.tool import extract_functions
from tests.util import get_readelf_exports

def candidate_util(candidate: Path):
    ground_truth = get_readelf_exports(candidate)

    with open(candidate, "rb") as f:
        data = f.read()

    predicted = extract_functions(data)
    
    assert set(ground_truth) == set(predicted), f"Mismatch in exports for {candidate}"

def test_dummy():
    candidate_util(Path('tests/dummy.so'))
