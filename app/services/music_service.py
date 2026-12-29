"""Fetch and normalize song data from the iTunes Search API."""
import httpx
import logging
from fastapi import HTTPException, status

ITUNES_API_URL = "https://itunes.apple.com/search"


async def search_music(term: str) -> dict:
    """
    Search for songs by keyword.

    Return the search status and a list of matching songs.
    Raise HTTPException if the search term is blank or the iTunes request fails.
    """
    if not term or not term.strip():
        raise HTTPException(status_code=400, detail="Search term is required")

    async with httpx.AsyncClient(timeout=10.0) as client:
        try:
            params = {
                "term": term,
                "media": "music",
                "entity": "song",
                "limit": 10,
                "country": "TW",
            }
            response = await client.get(ITUNES_API_URL, params=params)

            response.raise_for_status()

            # iTunes may return an HTML error page instead of JSON.
            data = response.json()

        except httpx.RequestError as exc:
            logging.exception("Network error occurred while requesting %r", exc.request.url)
            raise HTTPException(status_code=status.HTTP_502_BAD_GATEWAY, detail="Upstream service unreachable") from exc
        except httpx.HTTPStatusError as exc:
            logging.exception("Error response %d while requesting %r", exc.response.status_code, exc.request.url)
            raise HTTPException(status_code=status.HTTP_502_BAD_GATEWAY, detail="Upstream service returned an error") from exc

        except (ValueError, KeyError) as exc:
            logging.exception("Data format error")
            raise HTTPException(status_code=status.HTTP_502_BAD_GATEWAY, detail="Invalid data format from upstream") from exc

        results = data.get("results", [])

        clean_data = []
        for song in results:
            track_id = song.get("trackId")
            title = song.get("trackName")
            artist = song.get("artistName")

            if track_id and title and artist:
                clean_data.append({
                    "id": str(track_id),
                    "title": title,
                    "artist": artist,
                    "preview_url": song.get("previewUrl", ""),
                })

        return {"status": "success", "data": clean_data}
