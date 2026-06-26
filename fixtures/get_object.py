import uuid
import pytest

@pytest.fixture(scope='function')
def get_wrong_id():
    return "-"+ str(uuid.uuid4())