# Muziq Backend

Muziq searches the Taiwan iTunes catalog and returns up to 10 songs per request, with audio previews when available.

## Requirements

- [Python](https://www.python.org/downloads/) 3.10 or later. The examples use Python 3.13.
- Internet access to reach `https://itunes.apple.com`. No API key is required.

## Run locally

Run these commands from the project root. After the initial setup, repeat steps 2 and 4 to start a new session.

### 1. Create a virtual environment

```bash
python3.13 -m venv .venv
```

On Windows, use `py -3.13 -m venv .venv`.

### 2. Activate the virtual environment

- macOS or Linux — `source .venv/bin/activate`
- Windows PowerShell — `.\.venv\Scripts\Activate.ps1`
- Windows Command Prompt — `.venv\Scripts\activate.bat`

### 3. Install dependencies

```bash
python -m pip install -r requirements.txt
```

### 4. Start the development server

```bash
fastapi dev app/main.py
```

The server reloads automatically when you edit Python files. Try a search in [Swagger UI](http://127.0.0.1:8000/docs) or browse the API reference in [ReDoc](http://127.0.0.1:8000/redoc).

## Search for songs

`GET /api/v1/search` accepts one required string query parameter, `term`. Enter a song title, artist name, or other search phrase.

```bash
curl 'http://127.0.0.1:8000/api/v1/search?term=Beatles'
```

### Example response (200 OK)

```json
{
  "status": "success",
  "data": [
    {
      "id": "1441164805",
      "title": "Yesterday",
      "artist": "The Beatles",
      "previewUrl": "https://audio-ssl.itunes.apple.com/..."
    }
  ]
}
```

The example shows one result with a shortened preview URL. Check that `previewUrl` is neither empty nor null before playing the 30-second preview.

### Errors

- **422** — The request is missing the required `term` parameter.
- **500** — The search failed. The route currently returns this status for blank search terms and upstream errors as well.

## Configuration

No environment variables are required. To change the default route prefix, set `API_PREFIX` in your shell before starting the server. For example, setting it to `/api` changes the search endpoint from `/api/v1/search` to `/api/search`.

## Project structure

```text
muziq-rebuild-backend/
├── app/
│   ├── main.py                 # FastAPI entry point and router registration
│   ├── api/search.py           # Search endpoint
│   ├── services/music_service.py  # Asynchronous iTunes requests using HTTPX
│   └── model/song.py           # Pydantic response models
├── requirements.txt            # Python dependencies
├── .gitignore
└── README.md
```

## Data source and usage

Search results come from the [iTunes Search API](https://developer.apple.com/library/archive/documentation/AudioVideo/Conceptual/iTuneSearchAPI/). This backend is intended for learning and project use. Follow Apple's terms when using catalog data and previews.
