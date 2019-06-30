import extract_names
import pdb


def test_contains_nonlatin() -> None:
    assert not extract_names.contains_nonlatin("Stephanie")
    assert extract_names.contains_nonlatin(u"Маша")


def test_every_name() -> None:
    assert extract_names.every_name(
        "3/14 Jordan Casey McExample 555-010-0002 X 119 Paid cr card"
    ) == (
        "My name is Planet. My name is Fitness. My name is McExample. "
        "My name is X. My name is Paid. My name is cr. My name is card. "
    )


def test_no_google() -> None:
    actual = extract_names.extract_names(
        "12/31 -- Sage balloon drop -- off 555.010.0001 - paid, check deposited", 1, 1
    )
    expected = ["Sage"]
    if actual != expected:
        pdb.set_trace()
        extract_names.extract_names(
            "12/31 -- Sage balloon drop -- off 555.010.0001 - paid, check deposited",
            1,
            1,
        )
    else:
        extract_names.cache.save_cache()
    assert actual == expected
