import string

import pytest

from model.generator import (
    DEFAULT_PASSWORD_LENGTH,
    MAX_PASSWORD_LENGTH,
    MIN_PASSWORD_LENGTH,
    generate_password,
)


def test_generate_password_default_length():
    password = generate_password(DEFAULT_PASSWORD_LENGTH)
    assert len(password) == DEFAULT_PASSWORD_LENGTH


@pytest.mark.parametrize("length", [MIN_PASSWORD_LENGTH, 12, 32, MAX_PASSWORD_LENGTH])
def test_generate_password_length(length):
    assert len(generate_password(length)) == length


def test_generate_password_contains_each_selected_category():
    password = generate_password(
        8,
        use_lowercase=True,
        use_uppercase=True,
        use_digits=True,
        use_symbols=True,
    )

    assert any(character in string.ascii_lowercase for character in password)
    assert any(character in string.ascii_uppercase for character in password)
    assert any(character in string.digits for character in password)
    assert any(not character.isalnum() for character in password)


def test_generate_password_only_selected_characters():
    password = generate_password(
        20,
        use_lowercase=False,
        use_uppercase=False,
        use_digits=True,
        use_symbols=False,
    )

    assert password.isdigit()


def test_generate_password_requires_a_category():
    with pytest.raises(ValueError):
        generate_password(
            12,
            use_lowercase=False,
            use_uppercase=False,
            use_digits=False,
            use_symbols=False,
        )


def test_generate_password_invalid_length():
    with pytest.raises(ValueError):
        generate_password(MIN_PASSWORD_LENGTH - 1)
    with pytest.raises(ValueError):
        generate_password(MAX_PASSWORD_LENGTH + 1)
