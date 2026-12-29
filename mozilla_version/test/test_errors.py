import pytest

from mozilla_version.errors import PatternNotMatchedError
from mozilla_version.gecko import FirefoxVersion
from mozilla_version.version import BaseVersion


@pytest.mark.parametrize(
    "string, patterns, expected_message",
    (
        (
            "some string",
            ["one single pattern"],
            '"some string" does not match the pattern: one single pattern',
        ),
        (
            "some string",
            ["one pattern", "two patterns"],
            """"some string" does not match the patterns:
 - one pattern
 - two patterns""",
        ),
    ),
)
def test_pattern_not_matched_error_changes_its_error_message(
    string, patterns, expected_message
):
    with pytest.raises(PatternNotMatchedError) as exc_info:
        raise PatternNotMatchedError(string, patterns)

    assert exc_info.value.args == (expected_message,)


@pytest.mark.parametrize(
    "version_class, version_string",
    (
        (BaseVersion, "not a version"),
        (FirefoxVersion, "60.1"),
        (FirefoxVersion, "84.0b0"),
    ),
)
def test_parse_errors_have_a_common_type(version_class, version_string):
    from mozilla_version.errors import VersionParseError

    with pytest.raises(VersionParseError):
        version_class.parse(version_string)


def test_named_version_errors_are_still_value_errors():
    from mozilla_version.errors import (
        MissingFieldError,
        NoVersionTypeError,
        TooManyTypesError,
        VersionParseError,
    )

    for error_type in (
        PatternNotMatchedError,
        MissingFieldError,
        NoVersionTypeError,
        TooManyTypesError,
    ):
        assert issubclass(error_type, VersionParseError)
        assert issubclass(error_type, ValueError)


def test_pattern_not_matched_error_raises_if_badly_initialized():
    with pytest.raises(ValueError) as exc_info:
        raise PatternNotMatchedError("some string", patterns=())

    assert exc_info.value.args == ("At least one pattern must be provided",)
