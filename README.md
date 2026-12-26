# AI Employee Knowledge Assistant

## Project Overview

The AI Employee Knowledge Assistant is a Python-based application designed to answer employee queries using a local knowledge base. It retrieves relevant information from company policy documents, provides document summaries, and maintains conversation history.

The project demonstrates Python programming fundamentals and the basic architecture of an AI-powered knowledge assistant.

## Features

- Interactive command-line chatbot
- Keyword-based document retrieval
- Prompt cleaning and normalization
- Synonym recognition
- Relevance-based search scoring
- Automatic query intent identification and routing
- Document summarization
- Source filename identification
- Conversation history using JSON
- Duplicate question detection
- Application configuration
- Input validation and exception handling
- Estimated token usage
- Fallback responses for unavailable information

## Technologies Used

- Python 3
- JSON
- TXT files
- Python standard libraries:
  - os
  - re
  - json

## Project Structure

```text
AI_Knowledge_Assistant/
│
├── knowledge_base/
│   ├── HR_Policy.txt
│   ├── Project_Guidelines.txt
│   └── IT_FAQ.txt
│
├── screenshots/
├── main.py
├── assistant.py
├── config.py
├── document_manager.py
├── memory.py
├── conversation_history.json
├── .gitignore
└── README.md
```

## Module Description

| File | Purpose |
|---|---|
| main.py | Main application, menu, query routing and conversation history display |
| assistant.py | Prompt cleaning, keyword extraction, response generation and summarization |
| config.py | Application configuration and supported model settings |
| document_manager.py | Document loading, keyword search and relevance scoring |
| memory.py | Loading and saving conversation history with error handling |
| conversation_history.json | Persistent storage of conversation data |
| knowledge_base/ | Collection of sample organizational documents |
| screenshots/ | Application demonstration and testing evidence |

## Installation and Execution

1. Install Python 3.
2. Download or clone the project repository.
3. Open the project folder in VS Code.
4. Open the terminal inside the project directory.
5. Execute the following command:

```bash
python main.py
```

No external packages or API keys are required for the core version.

## Application Menu

```text
1. Chat with assistant
2. View conversation history
3. Exit
```

Select option 1 to interact with the assistant.

Type `back` to return to the main menu.

Document summaries can be requested directly through the chat interface.

## Application Configuration

The application configuration is maintained in `config.py`.

| Setting | Value |
|---|---|
| Application name | AI Employee Knowledge Assistant |
| Model | demo-model |
| Temperature | 0.7 |
| Maximum tokens | 500 |
| User name | Gatha |
| Memory enabled | True |

The model name, temperature and maximum token limit represent simulated model settings. No actual LLM API is called in the core version.

## Application Workflow

1. Load application configuration and saved conversation history.
2. Display the main menu.
3. Accept a question from the user.
4. Clean and validate the input.
5. Identify the intent of the question.
6. Route the request to document search or summarization.
7. Extract keywords and replace recognized synonyms.
8. Search the knowledge base and calculate relevance scores.
9. Return the most relevant matching information with its source.
10. Store the conversation in a JSON file.
11. Continue the interaction until the user exits.

## System Architecture

```text
User Input
    |
    v
Prompt Cleaning and Validation
    |
    v
Intent Identification
    |
    +-------------------------+
    |                         |
    v                         v
Knowledge Search       Document Summary
    |                         |
    v                         |
Keyword Extraction            |
    |                         |
    v                         |
Relevance Scoring             |
    |                         |
    +-------------------------+
                |
                v
       Structured Response
                |
                v
      Answer and Source Display
                |
                v
      JSON Conversation Storage
```

## Keyword Relevance Scoring

The assistant extracts meaningful keywords by removing common stop words and replacing recognized synonyms.

The extracted keywords are compared with words in the knowledge documents.

Relevance is calculated using:

```text
Relevance = Number of matched keywords / Total unique keywords
```

A minimum relevance threshold of 0.6 is used to reject weak matches.

For example, a question about the CEO's salary should not return general salary payment information merely because the word "salary" matches.

This approach improves retrieval accuracy but does not guarantee complete semantic understanding.

## Structured Request and Response

The application uses dictionaries to represent requests and responses.

### Example Request

```python
request = {
    "user_id": "Gatha",
    "model": "demo-model",
    "question": "When is payday?",
    "settings": {
        "model": "demo-model",
        "temperature": 0.7,
        "max_tokens": 500,
        "user_name": "Gatha",
        "memory_enabled": True
    }
}
```

### Example Response

```python
response = {
    "status": "success",
    "answer": "Salary is credited on the last working day of every month.",
    "source": "HR_Policy.txt",
    "tokens_used": 11
}
```

Token usage is estimated using word counts rather than actual LLM tokenization.

## Sample Questions and Results

| Question | Expected or observed result |
|---|---|
| What are the working hours? | 9 AM to 5 PM, Monday to Friday |
| When is payday? | Last working day of every month |
| How do I reset my password? | Through the IT portal |
| What is the probation period? | 3 months |
| How long is a sprint? | Two weeks |
| Can I work from home? | Twice a week with manager approval |
| What is the annual leave policy? | 15 days of annual paid leave |
| Summarize HR policies | Extractive summary of the HR policy document |
| What is the capital of France? | Information not found in the knowledge base |
| What is the CEO's salary? | Information not found in the knowledge base |

## Python Fundamentals Used

The project demonstrates all 12 Python programming topics required by the capstone assignment.

| No. | Python Topic | File | Implementation |
|---|---|---|---|
| 1 | Variables | main.py, config.py | question, response, choice, duplicate_count and APP_NAME |
| 2 | Data Types | config.py, main.py | Strings for questions and model names, integers for token limits, floats for temperature and Booleans for memory settings |
| 3 | Operators | main.py, document_manager.py, assistant.py | Duplicate count calculation, relevance scoring, comparisons and word-count estimates |
| 4 | If-Else | main.py, assistant.py | Menu selection, intent identification, input validation and response status checking |
| 5 | Loops | main.py, document_manager.py, assistant.py | while loops for continuous interaction and for loops for document processing and synonym replacement |
| 6 | Functions | main.py, assistant.py, document_manager.py, memory.py | Reusable functions for prompt cleaning, search, response generation, summarization and history management |
| 7 | Strings | assistant.py | lower(), strip(), split(), replace(), join() and regular expressions for prompt processing |
| 8 | Lists | main.py, assistant.py, document_manager.py | chat_history, extracted keywords and document search results |
| 9 | Dictionaries | config.py, main.py, assistant.py | Configuration settings, structured requests, responses and synonym mappings |
| 10 | Tuples and Sets | config.py, main.py, assistant.py, document_manager.py | supported_models tuple, unique_questions set, STOP_WORDS set and keyword intersection |
| 11 | File Handling | document_manager.py, memory.py | Reading TXT documents using open(), loading JSON using json.load() and saving JSON using json.dump() |
| 12 | Exception Handling | document_manager.py, memory.py | try-except blocks for missing files, invalid JSON, unreadable documents and file access errors |

## Required Reusable Functions

| Function | File | Purpose |
|---|---|---|
| clean_prompt() | assistant.py | Cleans and normalizes user input |
| extract_keywords() | assistant.py | Extracts meaningful keywords and handles synonyms |
| search_documents() | document_manager.py | Retrieves relevant document excerpts |
| generate_response() | assistant.py | Generates a structured simulated response |
| summarize_document() | assistant.py | Produces a simple extractive document summary |
| save_conversation() | memory.py | Saves conversation history to JSON |
| load_conversation() | memory.py | Loads and validates saved conversation data |
| calculate_token_usage() | assistant.py | Estimates token usage using word counts |
| display_chat_history() | main.py | Displays conversations and question statistics |
| process_question() | main.py | Identifies intent and routes requests |
| load_documents() | document_manager.py | Loads supported knowledge documents |
| count_words() | document_manager.py | Calculates document word counts |

## Conversation History and Duplicate Detection

Conversation history is stored in `conversation_history.json`.

Each conversation record contains:

- User question
- Assistant answer
- Source filename
- Estimated token usage

The application uses a set to identify unique questions after normalization.

The history display includes:

- Total recorded questions
- Unique questions
- Duplicate questions

Saved conversations can be retrieved when the application is restarted with memory enabled.

## Error Handling

The application includes handling for:

- Empty questions
- Invalid menu selections
- Missing knowledge folders
- Unsupported document formats
- Unreadable documents
- Missing conversation history files
- Malformed JSON data
- Invalid conversation records
- File access errors
- Questions with insufficient matching information

Helpful error messages are displayed instead of allowing common errors to crash the application.

## Testing and Demonstration

The application is tested using:

- Valid knowledge base questions
- Synonym-based questions
- Uppercase and lowercase inputs
- Document summarization requests
- Duplicate questions
- Out-of-scope questions
- Invalid menu selections
- Empty inputs
- Conversation persistence after restarting
- Missing knowledge folder scenarios

Demonstration screenshots are maintained in the `screenshots/` folder.

## Limitations

- The application uses simulated responses rather than a real large language model.
- Retrieval is based on keyword matching and relevance scoring.
- Complex or ambiguous questions may produce inaccurate results.
- Conversation history is stored but is not used for contextual reasoning.
- Document summarization uses a simple extractive approach.
- Token usage is estimated using word counts.
- Model temperature and maximum token settings are not applied to actual LLM generation.
- The application currently supports TXT knowledge documents.

## Future Enhancements

- Real LLM API integration
- Semantic search using embeddings
- Retrieval-Augmented Generation (RAG)
- Context-aware conversation memory
- Agent-style tool routing
- PDF and CSV document support
- Actual token usage and API cost monitoring
- Graphical user interface

## Conclusion

The AI Employee Knowledge Assistant demonstrates how Python programming fundamentals can be applied to develop a practical knowledge retrieval application.

The project combines document management, keyword-based retrieval, structured data, query routing, conversation persistence and exception handling.

It provides a foundation for developing more advanced AI applications using large language models, Retrieval-Augmented Generation and AI agents.

## Developer

**Gatha Sreesan**

Computer Science and Business Systems

Rajagiri School of Engineering and Technology