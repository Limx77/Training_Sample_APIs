import random

from faker import Faker

from Schemas.RestFulAPISchemas import RequestCreateObjectsSchema

fake = Faker()

def fake_id(min_id=1, max_id=11):
    return fake.random_int(min=min_id, max=max_id)

FIELD_GENERATORS = {
    "year": lambda: fake.year(),
    "price": lambda: random.randint(1, 100),
    "CPU model": lambda: fake.random_element([
        "Intel Core i5",
        "Intel Core i7",
        "Intel Core i9",
        "Apple M2",
        "Apple M3"
    ]),
    "Hard disk size": lambda: f"{random.choice([256, 512, 1024, 2048])} GB",
    "color": lambda: fake.color_name(),
    "capacity": lambda: f"{random.choice([64, 128, 256])} GB",
    "screen size": lambda: round(random.uniform(11, 17), 1),
    "description": lambda: fake.sentence()
}

def fake_data_response(min_fields=1, max_fields=5):
    fields = list(FIELD_GENERATORS.keys())

    chosen_fields = random.sample(
        fields,
        k=random.randint(min_fields, max_fields)
    )

    return {field: FIELD_GENERATORS[field]() for field in chosen_fields}


def fake_request_body():
    return RequestCreateObjectsSchema(
        name=fake.company(),
        data=fake_data_response()
    )

def fake_email():
    return fake.email()

def fake_password():
    return fake.password()

def fake_name():
    return fake.name()

import random
from typing import Any

def fake_data() -> dict[str, Any]:
    return {
        "year": random.randint(2018, 2025),
        "price": round(random.uniform(500, 3000), 2),
        "CPU model": random.choice([
            "Intel Core i5",
            "Intel Core i7",
            "Intel Core i9",
            "Apple M1",
            "Apple M2",
            "Apple M3",
        ]),
        "Hard disk size": random.choice([
            "256 GB",
            "512 GB",
            "1 TB",
            "2 TB",
        ]),
    }