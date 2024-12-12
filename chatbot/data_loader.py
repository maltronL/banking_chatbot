import json

def load_data(file_path):
    with open(file_path, 'r', encoding='utf-8-sig') as file:
        return json.load(file)

# Load the data
data = load_data('data/greetings.json')

###
# Implement the data loading in here, after the greeting logic works as desired,will have loaders as 
# gr_data -> for greeting, 
# ln_data->for loan, 
# acc_data-> for account data etc.
