import json

def load_data(file_path):
    with open(file_path, 'r', encoding='utf-8-sig') as file:
        return json.load(file)

# Load the data
data = load_data('data/greetings.json')
