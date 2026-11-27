


# Local AI Product Assistant from scratch

## Overview

A simple AI-powered store assistant built using Python and Ollama. The assistant uses a locally running language model to answer customer queries and retrieve product information from a local dataset using function calling (tool use).

The project demonstrates how an AI model can decide when to use external functions, execute them through Python, and use their results to generate responses.

## Features

- Uses Ollama to run a local AI model.
- Reads product information from a local dataset.
- Supports AI tool calling.
- Retrieves product prices using `lookup_price`.
- Retrieves product categories using `lookup_category`.
- Uses retrieved information to generate responses.
- Avoids guessing product information.

## Tools

The assistant currently has two tools available:

### 1. `lookup_price`

Retrieves the price of a product from the local product dataset.

- **Input:** Product name
- **Output:** Product price

### 2. `lookup_category`

Retrieves the category to which a product belongs.

- **Input:** Product name
- **Output:** Product category

## How Tool Calling Works

The project follows the tool-use loop:

1. The user sends a question to the AI model.
2. The model receives the system instructions and available tool definitions.
3. The model determines whether a tool is required to answer the question.
4. If necessary, the model generates a tool call containing the function name and arguments.
5. The Python program extracts the requested function and its arguments.
6. The Python program executes the corresponding function.
7. The tool result is returned to the AI model.
8. The AI model uses the result to generate a natural-language response.

If a tool is not required, the AI responds directly.

## Example

**User:** What is the price of a Laptop?

**AI:** Requests the `lookup_price` tool with the product name `Laptop`.

**Python:** Executes the function and retrieves the price from the dataset.

**Tool Result:** `55000`

**AI Response:** The Laptop costs ₹55,000.

## Technologies Used

- Python
- Ollama
- Pandas
- Local language model
- CSV/Excel product dataset

## Current Implementation

The current version supports two tools:

- `lookup_price`
- `lookup_category`

The user prompt is currently provided directly inside the Python message structure.

## Future Improvements

- Implement command-line interaction to allow users to enter queries dynamically.
- Alternatively, create a graphical user interface (GUI) for a more user-friendly experience.
- Improve handling of multiple tool calls in a single response.
- Handle missing products gracefully.
- Improve conversation handling to support multiple queries in a session.

