# Website Guardian

Website Guardian is a beginner-friendly Python command-line application that allows users to maintain a list of blocked websites. The project demonstrates file persistence using JSON, menu-driven applications, and basic CRUD (Create, Read, Update, Delete) operations.

> **Note:** This project currently manages a list of blocked websites only. Future versions will integrate with the Windows hosts file to automatically block and unblock websites.

---

## Features

- View blocked websites
- Add new websites
- Remove blocked websites
- Prevent duplicate entries
- Automatically save data to a JSON file
- Persistent storage between program launches
- Simple command-line interface

---

## Technologies Used

- Python 3
- JSON
- pathlib

---

## Project Structure

```
Website-Guardian/
├── main.py
├── blocked_sites.json
├── README.md
├── LICENSE
└── .gitignore
```

---

## How It Works

When the program starts, a menu is displayed allowing the user to:

1. View blocked websites
2. Add a website
3. Remove a website
4. Exit

All website entries are stored in `blocked_sites.json`, allowing the list to persist between sessions.

---

## Example

```
==== Website Guardian ====

1. View blocked website
2. Add website
3. Remove website
4. Exit

Please select one of the above options:
```

---

## Skills Demonstrated

- Functions
- Conditional statements
- Loops
- Lists and dictionaries
- JSON file handling
- Reading and writing files
- User input validation
- Menu-driven program design
- Data persistence

---

## Future Improvements

- Windows hosts file integration
- Automatically block/unblock websites
- Search blocked websites
- Sort websites alphabetically
- Improved input validation
- Graphical user interface using PySide6

---

## Learning Goals

This project was created as part of a Python learning roadmap focused on building practical applications while reinforcing core programming concepts. The primary objective was to gain experience working with persistent data, JSON files, and command-line application design.

---

## License

This project is licensed under the MIT License.