# Company Search Tool

## Overview

Company Search Tool is a simple Flask-based web application that allows users to search company-related information from indexed PDF and text files.

The project extracts content from documents, indexes the data, and provides a searchable interface through a web browser.

This project demonstrates:
- File handling
- Text extraction
- Search indexing
- Flask web development
- Backend logic implementation

---

## Project Objective

The main objective of this project is to create a lightweight search engine for company documents and records.

Users can:
- Store company-related files
- Index documents
- Search keywords quickly
- Retrieve matching information efficiently

---

## Technologies Used

- Python
- Flask
- HTML
- CSS
- Whoosh (Search Indexing)
- PDF Text Extraction Libraries

---

## Project Structure

```text
company_search_tool/
│
├── app.py
├── requirements.txt
├── .gitignore
├── README.md
│
├── data/
│   └── Stores PDF and text documents
│
├── search_engine/
│   ├── extractor.py
│   ├── indexer.py
│   ├── search.py
│   └── __init__.py
│
├── templates/
│   ├── index.html
│   └── login.html
│
└── indexdir/
    └── Generated search indexes
```

---

## Modules Description

### app.py
Main Flask application file responsible for:
- Routing
- Handling requests
- Connecting frontend with backend logic

### extractor.py
Extracts text from PDF and text documents.

### indexer.py
Creates searchable indexes from extracted data.

### search.py
Handles keyword searching and result retrieval.

### templates/
Contains frontend HTML pages used in the application.

### data/
Stores documents used for indexing and searching.

---

## How the Project Works

1. User adds company-related files into the `data` folder.
2. Text is extracted from documents.
3. Search indexes are created using indexing modules.
4. User enters keywords in the web interface.
5. Matching results are displayed.

---

## Features

- PDF and text file support
- Fast keyword searching
- Simple web interface
- Modular code structure
- Beginner-friendly implementation

---

## Future Improvements

- Add database integration
- Add user authentication
- Improve UI design
- Add advanced filtering
- Deploy online using cloud services

---

## Learning Outcomes

This project helps in understanding:
- Flask web applications
- Information retrieval systems
- Search indexing concepts
- File processing in Python
- Backend development basics

---

## Author

Developed as a college mini project for learning and academic purposes.