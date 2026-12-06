# List comprehension
students = [
    {"name": "Anil", "skills": "python, sql, git", "score": 78},
    {"name": "Bhavya", "skills": "Python,Django", "score": 91},
    {"name": "Charan", "skills": "html, css, python", "score": 55},
    {"name": "Divya", "skills": "SQL, pandas", "score": 84}
]

# 1. Map skills to students
def map_skills_to_students(student_list):
    skill_map = {}
    for s in student_list:
        skills = [skill.strip().lower() for skill in s['skills'].split(',') if skill.strip()]
        for skill in skills:
            if skill not in skill_map:
                skill_map[skill] = []
            skill_map[skill].append(s['name'])
    return skill_map

skills_dictionary = map_skills_to_students(students)
print("1. Skill Map:")
print(skills_dictionary)

# 2. List comprehension for students scoring >= 75
high_scorers = [s['name'] for s in students if s['score'] >= 75]
print("\n2. Students scoring  equal to 75 or  more :")
print(high_scorers)

# 3. Sort students from highest to lowest score using sorted() with lambda
sorted_students = sorted(students, key=lambda x: x['score'], reverse=True)
print("\n3. Students ranked from highest to lowest score:")
for student in sorted_students:
    print(f"{student['name']}: {student['score']}")


# output:
# 1. Skill Map:
# {'python': ['Anil', 'Bhavya', 'Charan'], 'sql': ['Anil', 'Divya'], 'git': ['Anil'], 'django': ['Bhavya'], 'html': ['Charan'], 'css': ['Charan'], 'pandas': ['Divya']}

# 2. Students scoring  equal to 75 or more:
# ['Anil', 'Bhavya', 'Divya']

# 3. Students ranked from highest to lowest score:
# Bhavya: 91
# Divya: 84
# Anil: 78
# Charan: 55