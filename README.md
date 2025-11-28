# Local Embeddings

A CLI tool to generate text embeddings using Google's Gemini models.

## Prerequisites

- Python 3.12+
- Google GenAI API Key (Get one from [Google AI Studio](https://aistudio.google.com/apikey))

## Installation

Install the project dependencies:

```bash
pip install .
```

## Setup

Update `main.py` with your Google GenAI API key:

```python
# In main.py
client = genai.Client(api_key="YOUR_API_KEY")
```

## Usage

Run the script providing the text content as a positional argument:

```bash
python main.py "What is the meaning of life?"
```

The script will output the embedding vector for the provided text.

