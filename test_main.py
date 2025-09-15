import pytest
from main import create_progress_bar

# Tests for create_progress_bar
def test_create_progress_bar_zero_total():
    """Test that create_progress_bar handles total=0 without crashing."""
    # This test should fail before the fix, and pass after.
    assert create_progress_bar(0, 0) == "[░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░] 0.0%"
