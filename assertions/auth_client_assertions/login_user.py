from assertions.base import assert_equal, assert_is_jwt


def assert_login_user(actual, expected):
    assert_equal(actual.user.email, expected.user.email)
    assert_equal(actual.user.name, expected.user.name)
    assert_equal(actual.user.id, expected.user.id)
    assert_is_jwt(expected.token)
    assert_equal(actual.token_type, 'Bearer')
    assert_equal(actual.expires_in, 3600)
