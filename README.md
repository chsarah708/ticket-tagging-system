# Ticket Tagging System

[![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)](https://www.python.org/)
[![Ollama](https://img.shields.io/badge/Ollama-Llama2-green.svg)](https://ollama.ai/)

An automated system for intelligently tagging support tickets using Large Language Models (LLMs). This project leverages Llama 2 7B via Ollama to analyze ticket content and assign appropriate tags for better organization and routing.

## Features

- **Automated Tagging**: Uses LLM to analyze ticket content and assign relevant tags
- **Configurable Tags**: Easily customizable list of valid tags via configuration
- **Local LLM Integration**: Runs entirely locally using Ollama for privacy
- **Simple API**: Clean functions for easy integration into larger systems
- **Test Interface**: Command-line testing with sample tickets

## Project Structure

```
ticket-tagging-system/
├── config.py              # Configuration file with valid tags
├── ticket_tagger.py       # Core tagging logic and LLM integration
├── main.py                # Entry point for testing and demonstration
├── requirements.txt       # Python dependencies
├── README.md              # This file
└── __pycache__/           # Python bytecode cache
```

## Installation

### Prerequisites
- Python 3.8 or higher
- Ollama installed and running
- Llama 3 model pulled in Ollama

### Setup
1. Clone or download the repository.
2. Navigate to the project directory:
   ```bash
   cd ticket-tagging-system
   ```
3. Create a virtual environment (recommended):
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```
4. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
5. Ensure Ollama is running:
   ```bash
   ollama serve
   ```
6. Pull the Llama 2 model:
   ```bash
   ollama pull llama2:7b
   ```

## Usage

### Testing the System
Run the main script to test with sample tickets:
```bash
python main.py
```

This will demonstrate the tagging system with predefined sample tickets and show the assigned tags.

### Using the Tagger Module
Import and use the tagging functions in your code:

```python
from ticket_tagger import tag_ticket

# Tag a single ticket
ticket_content = "My internet connection is very slow and keeps dropping."
tags = tag_ticket(ticket_content)
print(f"Assigned tags: {tags}")
```

### Configuration
Edit `config.py` to customize the list of valid tags:

```python
VALID_TAGS = [
    "technical_issue",
    "billing",
    "account",
    "feature_request",
    "bug_report",
    "general_inquiry"
]
```

## How It Works

1. **Input Processing**: Ticket content is formatted with context and instructions
2. **LLM Analysis**: Llama 3 analyzes the content and understands the ticket's nature
3. **Tag Assignment**: Based on the analysis, appropriate tags are selected from the valid list
4. **Output**: Returns a list of relevant tags for the ticket

## Skills Demonstrated

- Large Language Model integration
- Prompt engineering for specific tasks
- Local AI deployment and management
- Modular code design for reusability
- Configuration management
- Error handling and validation

## Technologies Used

- **Python**: Core programming language
- **Ollama**: Local LLM runtime
- **Llama 2 7B**: Meta's open-source large language model
- **Requests**: HTTP library for API calls

## Use Cases

- **Customer Support**: Automatically categorize incoming support tickets
- **Help Desk**: Route tickets to appropriate teams based on tags
- **Issue Tracking**: Organize bug reports and feature requests
- **Content Classification**: Tag and categorize various types of text content

## Contributing

This is an educational project demonstrating LLM applications. Feel free to:
- Experiment with different models
- Add more sophisticated tagging logic
- Integrate with ticketing systems
- Improve prompt engineering

## License

This project is for educational purposes only.