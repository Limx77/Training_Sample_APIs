

def assert_delete_object(response, id_deleted_user):
    assert response.message == f"Object with id = {id_deleted_user} has been deleted."