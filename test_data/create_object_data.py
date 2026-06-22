from faker import Faker
faker = Faker()

empty_name = {
  "name": "",
  "data": {
    "year": 2019,
    "price": 1849.99,
    "CPU model": "Intel Core i9",
    "Hard disk size": "1 TB"
  }
}

empty_data = {
  "name": f"{faker.first_name()} {faker.last_name()}",
  "data": {}
}

massive_data = {
  "name": f"{faker.first_name()} {faker.last_name()}",
  "data": ["mom", "dad", 123, f"4+5 = {4+5}"]
}