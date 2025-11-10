import requests
url = "https://uselessfacts.jsph.pl/api/v2/facts/random?language=en"

def answer():
    response = requests.get(url)
    if response.status_code == 200:
        useless_facts = response.json()
        print(useless_facts ["text"])
    else:
        print("Failed to fetch the fact")


while True:
    user_answer = input("Would you like to hear a fun fact?").lower()
    if user_answer == "yes":
        answer()
    else:
        break


