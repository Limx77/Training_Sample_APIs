from typing import Any

def assert_status_code(actual: int, expected: int):
    assert actual == expected, (
        "Incorrect response status-code."
        f"Expected status code: {expected}"
        f"Actual status code: {actual}"
    )


def assert_equal(actual: Any, expected: Any, name: str= None):
    assert actual == expected, (
        f"Incorrect value: {name}"
        f"Expected value: {expected}"
        f"Actual value: {actual}"
    )

def assert_is_true(actual: Any):
    assert actual, (
        f"Incorrect value: {actual}"
        f"Expected true value but got: {actual}"
    )

def assert_is_false(actual: Any):
    assert not actual, (
        f"Expected empty value but got: {actual}"
    )

def assert_not_equal(actual: Any, expected: Any, name: str= None):
    assert actual != expected, (
        f"Incorrect value: {name}"
        f"Expected value: {expected}"
        f"Actual value: {actual}"
    )

def assert_is_jwt(token: str):
    parts = token.split(".")
    assert len(parts) == 3, "Token is not a valid JWT"
    assert all(parts), "JWT contains empty parts"