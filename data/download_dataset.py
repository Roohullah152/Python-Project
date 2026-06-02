"""Download the Student Performance dataset from Kaggle or generate sample data."""
import os
import sys

def generate_sample_data(output_path):
    """Generate a realistic Student Performance dataset."""
    import random
    random.seed(42)
    
    genders = ['male', 'female']
    races = ['group A', 'group B', 'group C', 'group D', 'group E']
    education_levels = [
        "some high school", "high school", "some college",
        "associate's degree", "bachelor's degree", "master's degree"
    ]
    lunch_types = ['standard', 'free/reduced']
    test_prep = ['none', 'completed']
    
    rows = []
    n = 1000
    for i in range(n):
        gender = random.choice(genders)
        race = random.choice(races)
        edu = random.choice(education_levels)
        lunch = random.choice(lunch_types)
        prep = random.choice(test_prep)
        
        base = random.gauss(65, 15)
        math = max(0, min(100, int(base + random.gauss(0, 5))))
        reading = max(0, min(100, int(base + random.gauss(3, 5))))
        writing = max(0, min(100, int(base + random.gauss(2, 6))))
        
        if lunch == 'standard':
            math += random.randint(0, 5)
            reading += random.randint(0, 5)
            writing += random.randint(0, 5)
        if prep == 'completed':
            math += random.randint(0, 7)
            reading += random.randint(0, 7)
            writing += random.randint(0, 7)
        
        math = max(0, min(100, math))
        reading = max(0, min(100, reading))
        writing = max(0, min(100, writing))
        
        # Add some missing values
        if random.random() < 0.02:
            math = ''
        if random.random() < 0.02:
            reading = ''
        if random.random() < 0.02:
            writing = ''
        
        rows.append(f'{gender},{race},{edu},{lunch},{prep},{math},{reading},{writing}')
    
    # Add a few duplicate rows
    for _ in range(5):
        rows.append(rows[random.randint(0, len(rows) - 1)])
    
    random.shuffle(rows)
    
    header = "gender,race/ethnicity,parental level of education,lunch,test preparation course,math score,reading score,writing score"
    with open(output_path, 'w') as f:
        f.write(header + '\n')
        for row in rows:
            f.write(row + '\n')
    
    print(f"Generated {len(rows)} records at {output_path}")

if __name__ == '__main__':
    data_dir = os.path.dirname(os.path.abspath(__file__))
    output_path = os.path.join(data_dir, 'StudentsPerformance.csv')
    generate_sample_data(output_path)
