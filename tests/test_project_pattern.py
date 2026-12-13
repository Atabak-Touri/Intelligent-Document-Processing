import re

pattern = r"\bPROJECT-[A-Z]+-\d{2}\b"

test_text = """
The team is working on PROJECT-ORION-27.
Another project is PROJECT-ALPHA-03.
The project is called PROJECT-ORION.
This is not valid: project-orion-27.
"""

matches = re.findall(pattern, test_text)

for match in matches:
    print(match)