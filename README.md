# Legal Email Assistant

A prototype AI assistant that analyzes legal emails and drafts replies using a modular, agent-based architecture.

## Overview

This project implements a Legal Email Assistant with two main functions:
1.  **Email Analysis**: Extracts structured data (intent, parties, questions, etc.) from raw email text.
2.  **Draft Reply**: Generates a professional legal reply based on the analysis and provided contract clauses.

It uses **LangGraph** for the workflow and **LangChain** for LLM interactions.

## Project Structure

-   `email_assistant.py`: Main entry point.
-   `src/`: Source code modules.
    -   `analysis.py`: Email analysis logic.
    -   `drafting.py`: Reply drafting logic.
    -   `graph.py`: LangGraph workflow definition.
    -   `state.py`: State schema definition.
-   `tests/`: Unit tests.

## Dependencies

-   Python 3.9+
-   `langchain`
-   `langchain-openai`
-   `langgraph`
-   `pydantic`
-   `python-dotenv`

## Setup

1.  Clone the repository.
2.  Install dependencies:
    ```bash
    pip install -r requirements.txt
    ```
3.  Set up your environment variables. Create a `.env` file in the root directory:
    ```
    OPENAI_API_KEY=your_api_key_here
    ```

## Usage

Run the main script to see the assistant in action with the sample email:

```bash
python email_assistant.py
```

## Architecture

The system is built as a graph of nodes:
1.  **Analyze Email Node**: Uses an LLM with structured output to parse the email.
2.  **Draft Reply Node**: Uses the analysis and contract text to generate a response.

The state flows through these nodes, accumulating information.

## Mock Fallback

To ensure the application runs even without a valid API key (or if quota is exceeded), I have implemented a **Mock Fallback** mechanism.
-   If the OpenAI API returns an error (e.g., 429 Insufficient Quota), the system will print a warning and use hardcoded mock data for the analysis and drafting steps.
-   This allows you to verify the application flow and architecture without incurring costs.
