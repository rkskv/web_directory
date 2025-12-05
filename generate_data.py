import json
import random

def generate_simulated_data(num_records=100):
    data = []
    for i in range(num_records):
        data.append({
            "id": i,
            "url": f"http://example{i}.com",
            "title": f"Example Website {i}",
            "description": f"This is a description for example website {i}.",
            "keywords": ["example", f"site{i}"]
        })
    with open('data/metadata.json', 'w') as f:
        json.dump(data, f, indent=4)

if __name__ == '__main__':
    generate_simulated_data()
