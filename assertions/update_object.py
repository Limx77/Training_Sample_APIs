from assertions.base import assert_not_equal, assert_equal


def assert_update_object(actual, expected):
    assert_equal(actual.id, expected.id, "id")
    assert_not_equal(actual.name, expected.name, "name")
    assert_not_equal(actual.data, expected.data, "data")