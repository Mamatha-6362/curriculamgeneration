# CurriForge

Generative AI-Powered Curriculum Design System.

## Setup

1.  **Install Python**: Ensure Python 3.8+ is installed.
2.  **Install Dependencies**:
    ```bash
    pip install -r requirements.txt
    ```
    If `pip` is not found, try:
    ```bash
    py -m pip install -r requirements.txt
    ```

3.  **Environment Variables**:
    Create a `.env` file in the root directory and add your Google Gemini API key:
    ```
    GEMINI_API_KEY=your_api_key_here
    ```

## Running the Application

Run the server using `uvicorn`:

```bash
uvicorn main:app --reload
```

Then open your browser at [http://localhost:8000](http://localhost:8000).

## Usage

1.  Enter a topic (e.g., "Web Development with React").
2.  Select level and duration.
3.  Click "Generate Curriculum".
