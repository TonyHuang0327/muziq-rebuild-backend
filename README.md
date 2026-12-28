# Muziq Backend

Muziq searches the Taiwan iTunes catalog and returns up to 10 songs per request, with audio previews when available.

## Requirements

- Install [uv](https://docs.astral.sh/uv/getting-started/installation/) to manage Python and project dependencies.
- The project supports Python 3.10 or later. For local development, uv uses Python 3.14 as specified in `.python-version` and downloads it if needed.
- Internet access is required to reach `https://itunes.apple.com`. No API key is required.

## Run locally

From the project root, create the virtual environment and install the dependencies pinned in `uv.lock`.

```bash
uv sync --locked
```

Start the development server with the following command. You can reuse it in a new terminal without activating `.venv`.

```bash
uv run fastapi dev app/main.py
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
├── .python-version             # Local Python version
├── pyproject.toml              # Project metadata and direct dependencies
├── uv.lock                     # Resolved dependency versions
├── .gitignore
└── README.md
```

## Data source and usage

Search results come from the [iTunes Search API](https://developer.apple.com/library/archive/documentation/AudioVideo/Conceptual/iTuneSearchAPI/). This backend is intended for learning and project use. Follow Apple's terms when using catalog data and previews.
