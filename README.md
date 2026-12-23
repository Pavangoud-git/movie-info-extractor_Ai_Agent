# 🎬 Movie Information Extractor

A Streamlit app that turns a plain movie paragraph into structured information using LangChain and the `openai/gpt-oss-120b` model on Groq.

## Features

- Paste any movie paragraph and extract its details in one click
- Returns title, release year, genre, director, cast, rating and a summary
- Output format defined with a Pydantic schema
- Simple web interface built with Streamlit

## Tech Stack

- Python
- LangChain
- Groq
- Pydantic
- Streamlit

## Setup

1. Clone the repository

   ```bash
   git clone https://github.com/<your-username>/movie-info-extractor.git
   cd movie-info-extractor
   ```

2. Install the dependencies

   ```bash
   pip install streamlit langchain-core langchain-groq pydantic python-dotenv
   ```

3. Create a `.env` file in the project folder

   ```
   GROQ_API_KEY=your_api_key_here
   ```

4. Run the app

   ```bash
   streamlit run movie_schema_app.py
   ```

## Example

**Input**

> Inception, released in 2010 and directed by Christopher Nolan, is a science fiction thriller starring Leonardo DiCaprio and Tom Hardy.

**Sample output** (wording may vary)

```json
{
  "title": "Inception",
  "release_year": 2010,
  "genre": ["Science Fiction", "Thriller"],
  "director": "Christopher Nolan",
  "cast": ["Leonardo DiCaprio", "Tom Hardy"],
  "rating": null,
  "summary": "Inception is a 2010 science fiction thriller directed by Christopher Nolan, starring Leonardo DiCaprio and Tom Hardy."
}
```

## Note

The app shows the model's reply as is and does not validate it against the schema.
