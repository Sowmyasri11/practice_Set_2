ships_data = {
    "Ship1": {
        "Container1": [
            {"name": "Glassware", "type": "Fragile", "weight": 12, "destination": "LON"},
            {"name": "Books", "type": "Non-Fragile", "weight": 8, "destination": "NYC"}
        ],
        "Container2": [
            {"name": "Mirror", "type": "Fragile", "weight": 15, "destination": "LON"},
            {"name": "Laptop", "type": "Fragile", "weight": 5, "destination": "LON"}
        ]
    }
}


def get_fragile_items(ships):
    return [
        item["name"]
        for ship in ships.values()
        for container in ship.values()
        for item in container
        if item["type"] == "Fragile"
           and item["destination"] == "LON"
           and item["weight"] > 10

    ]


result = get_fragile_items(ships_data)
print(result)
