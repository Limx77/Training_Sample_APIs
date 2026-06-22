from Schemas.RestFulAPISchemas import ResponseCreateObjectsSchema
from assertions.base import assert_is_true, assert_is_false


def assert_create_object_response(response_data: ResponseCreateObjectsSchema):
    assert_is_true(response_data.id)
    assert_is_true(response_data.name)
    assert_is_true(response_data.data)
    assert_is_true(response_data.created_at)


def assert_create_object_without_name_response(response_data: ResponseCreateObjectsSchema):
    assert_is_true(response_data.id)
    assert_is_false(response_data.name)
    assert_is_true(response_data.data)
    assert_is_true(response_data.created_at)

def assert_create_object_without_data_response(response_data: ResponseCreateObjectsSchema):
    assert_is_true(response_data.id)
    assert_is_true(response_data.name)
    assert_is_false(response_data.data)
    assert_is_true(response_data.created_at)