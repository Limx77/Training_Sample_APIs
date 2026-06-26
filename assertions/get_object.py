from assertions.base import assert_equal


def assert_get_object(actual, expected):
    assert_equal(actual.id, expected.id, "id")
    assert_equal(actual.name, expected.name, "name")
    assert_equal(actual.data, expected.data, "data")


def assert_get_object_with_wrong_id(actual, wrong_id):
    assert_equal(actual.error, f"Object with id={wrong_id} was not found.")
