"""The adoption verifier must never write generated files into a checkout."""

from pathlib import Path

WORKFLOW = Path(__file__).resolve().parents[1] / ".github" / "workflows" / "adoption-verifier.yml"


def test_receipt_and_generated_files_stay_outside_both_checkouts() -> None:
    text = WORKFLOW.read_text()
    assert "tee verifier-receipt.txt" not in text
    assert 'tee "$RUNNER_TEMP/verifier-receipt.txt"' in text
    assert "path: ${{ runner.temp }}/verifier-receipt.txt" in text
    assert "Prove both checkouts stayed pristine" in text
