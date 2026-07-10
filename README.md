# Python File Handling CLI Tool

A professional command-line interface (CLI) application developed in Python that performs CRUD (Create, Read, Update, Delete) operations on local files. This project utilizes Python's built-in `pathlib` and `os` modules to handle file system operations safely and efficiently.

## 🚀 Features

- **File Discovery:** Automatically scans and lists all files within the current working directory before performing operations.
- **Create File:** Prompts for a file name and writes initial custom content. Prevents overwriting if the file already exists.
- **Read File:** Safe file reading with validation. Displays file content directly in the console.
- **Update File:** Offers multiple update modalities:
  1. Rename existing files.
  2. Overwrite data completely.
  3. Append new data seamlessly without losing existing content.
- **Delete File:** Securely removes files from the system after verifying their existence.
- **Robust Error Handling:** Integrated exception safety (`try-except` blocks) to handle invalid inputs, missing files, or system constraints.

## 🛠️ Tech Stack & Prerequisites

- **Language:** Python 3.x
- **Modules Used:** `pathlib`, `os` (Standard Libraries - No external installation required)

## 💻 How to Run the Project

1. Clone this repository to your local machine:
   ```bash
   git clone <YOUR_REPOSITORY_LINK_HERE>
   ```

2. Navigate into the project directory:
   ```bash
   cd <YOUR_PROJECT_FOLDER_NAME>
   ```

3. Execute the script via the command line:
   ```bash
   python3 main.py
   ```

4. Follow the interactive screen prompts by entering numbers (1-4) to perform file operations.
