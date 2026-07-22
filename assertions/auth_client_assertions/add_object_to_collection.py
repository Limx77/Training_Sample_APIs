from assertions.base import assert_equal


def assert_add_object_to_collection(actual, expected):
    assert_equal(actual.name, expected.name)
    assert_data(actual, expected)

def assert_data(actual_data, expected_data):
    actual = actual_data.data
    expected = expected_data.data

    for field, value in actual.items():
        assert field in expected.keys()
        assert_equal(value, expected[field])