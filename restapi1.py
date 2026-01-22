import requests

URL ="http://api.open-notify.org/astros.json"

response = requests.get(URL)

if response.ok:
    print("Connected")
else:
    print("Check url")
output = response.json().get('people')
#print(output)

for person in output:

    print(person.get('name'))

print("Number of people:", len(output))