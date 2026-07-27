import json
from pathlib import Path


def menu():
    print("==== Website Guardian ====\n\n"
    "1. View blocked website\n"
    "2. Add website\n"
    "3. Remove website\n"
    "4. Exit\n")

    selection = input("Please select one of the above options: ")

    if selection == "1":
        view_websites()
        return True
    elif selection == "2":
        add_websites()
        return True
    elif selection == "3":
        delete_websites()
        return True
    elif selection == "4":
        return False
    else:
        print("Invalid Selection. Please try again.")
        return True

guardian_links = Path("blocked_sites.json")

def view_websites():
    if guardian_links.stat().st_size == 0:
        print("==== Website Guardian ===="
        "\n\nNo Websites found")
        return
    
    with guardian_links.open("r") as file:
        links = json.load(file)

    print("==== Website Guardian ====\n\n")
    for number, link in enumerate(links, start=1):
        print(f"{number}. {link['Website']}")

    input("\nPress Enter to continue...")

def add_websites():
    website = input("==== Website Guardian ====\n\n What is the website you want to block: ").strip().lower()

    website_entry = {
        "Website": website
    }

    with guardian_links.open("r") as file:
        links = json.load(file)

    for link in links:
        if website == link["Website"]:
            print("Website is already inside the blocked links list.")
            input("Press Enter to continue...")
            return

    save_websites(website_entry)

def save_websites(website_entry):
    guardian_links.parent.mkdir(parents=True,exist_ok=True)
    guardian_links.touch(exist_ok=True)
    links = []

    if guardian_links.stat().st_size > 0:
        with guardian_links.open("r") as file:
            links = json.load(file)

    links.append(website_entry)

    with guardian_links.open("w") as file:
        json.dump(links, file, indent=4)
    print("Website saved successfully.")
    input("\nPress Enter to continue...")

def delete_websites():
    if guardian_links.stat().st_size == 0:
        print("==== Website Guardian ===="
            "\n\nNo Websites found")
        return

    with guardian_links.open("r") as file:
        links = json.load(file)

    print("==== Website Guardian ====\n\n")
    for number, link in enumerate(links, start=1):
        print(f"{number}. {link['Website']}")

    delete_request = int(input("\nWhich website would you like to delete?: "))

    if delete_request < 1 or delete_request > len(links):
        print("Please input a valid number.")
        return

    links.pop(delete_request - 1)
    print("==== Website Guardian ====\n\nLink Deleted")

    with guardian_links.open("w") as file:
        json.dump(links, file, indent=4)

    input("\nPress Enter to continue...")

selecting = True

while selecting:
    selecting = menu()