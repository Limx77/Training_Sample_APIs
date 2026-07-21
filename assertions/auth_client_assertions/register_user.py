from assertions.base import assert_equal, assert_is_jwt


def assert_register_user(actual, expected):
    assert_equal(actual.user.email, expected.email)
    assert_equal(actual.user.name, expected.name)
    assert_is_jwt(actual.token)
    assert_equal(actual.token_type, 'Bearer')
    assert_equal(actual.expires_in, 3600)
