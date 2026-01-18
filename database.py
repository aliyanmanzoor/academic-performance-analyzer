import json
import os

class DatabaseHandler:
    def __init__(self, filepath='data/student.json'):
        self.filepath = filepath
        os.makedirs(os.path.dirname(self.filepath), exist_ok=True)

    def save_data(self, student_list):
        data = [s.to_dict() for s in student_list]
        with open(self.filepath, 'w') as f:
            json.dump(data, f, indent=4)

    def load_data(self):
        if not os.path.exists(self.filepath):
            return []
        with open(self.filepath, 'r') as f:
            return json.load(f)