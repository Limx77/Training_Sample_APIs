from assertions.base import assert_equal


def assert_get_object(actual, expected):
    assert_equal(actual.id, expected.id, "id")
    assert_equal(actual.name, expected.name, "name")
    assert_equal(actual.data, expected.data, "data")