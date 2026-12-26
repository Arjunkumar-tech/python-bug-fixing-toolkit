import pytest

from examples.division_fix import safe_divide
from examples.data_validation import validate_user
from examples.file_handling import read_text_file


def test_safe_divide():
    assert safe_divide(100, 5) == 20


def test_division_by_zero():
    with pytest.raises(ValueError):
        safe_divide(10, 0)


def test_invalid_division_type():
    with pytest.raises(TypeError):
        safe_divide("10", 2)


def test_valid_user():
    user = validate_user("Arjun", 20, "test@example.com")
    assert user["name"] == "Arjun"


def test_invalid_age():
    with pytest.raises(ValueError):
        validate_user("Arjun", -1, "test@example.com")


def test_missing_file(tmp_path):
    with pytest.raises(FileNotFoundError):
        read_text_file(tmp_path / "missing.txt")
