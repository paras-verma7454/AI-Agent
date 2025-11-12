# Gemini Function Calling Demo

This repository demonstrates how to use function calling with the Google Gemini API in both Python and Node.js.

The example code shows how to define a function (`sum`), make a request to the Gemini model that triggers the function, and then send the function's result back to the model to get a final, human-readable response.

## Project Structure

```
.
├── .env.example      # Example environment file
├── index.js          # Node.js implementation
├── main.py           # Python implementation
├── package.json      # Node.js dependencies
└── requirements.txt  # Python dependencies
```

## Prerequisites

### General

- You will need a Google API Key for the Gemini API. You can obtain one from the [Google AI Studio](https://aistudio.google.com/app/apikey).

### Python

- Python 3.x
- `pip` for installing packages

### Node.js

- Node.js (v18 or higher recommended)
- `npm` for installing packages

## Setup and Installation

1.  **Clone the repository:**
    ```bash
    git clone <repository-url>
    cd <repository-directory>
    ```

2.  **Create a `.env` file:**
    Copy the `.env.example` file to a new file named `.env`.
    ```bash
    cp .env.example .env
    ```
    Open the `.env` file and add your Google API Key:
    ```
    GOOGLE_API_KEY="YOUR_API_KEY"
    ```

3.  **Install dependencies:**

    -   **For Python:**
        ```bash
        pip install -r requirements.txt
        ```

    -   **For Node.js:**
        ```bash
        npm install
        ```

## Usage

Both the Python and Node.js scripts perform the same action:

1.  They define a `sum` function that can be called by the Gemini model.
2.  They send a prompt to the model: "What is the sum of 2 and 3".
3.  The model recognizes that the `sum` function should be called and returns the function call information.
4.  The script executes the `sum` function with the provided arguments (2 and 3).
5.  The result of the function is sent back to the model.
6.  The model uses the function's result to generate a final answer.

### Running the Python script

```bash
python main.py
```

### Running the Node.js script

```bash
node index.js
```

### Expected Output

For both scripts, the output will be similar to this:

```
Executing: sum with args: { a: 2, b: 3 }
The sum of 2 and 3 is 5.
```
