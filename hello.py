import json

# 1. PC එකේ තියෙන 'data.json' file එක විවෘත කර කියවීම
with open("data.json", "r") as fil:
    data = json.load(fil)

# 2. දැන් 'data' කියන්නේ සාමාන්‍ය Python Dictionary එකක්. ඒකේ දත්ත පාවිච්චි කිරීම:
print("නම:", data["name"])
print("විශ්වවිද්‍යාලය:", data["university"])
print("GPA අගය:", data["gpa"])
print("Class:",data["class"])