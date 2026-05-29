# Importing the app 
from main import app
from url_services import get_mapping_services, store_mapping_services, get_click_counts
from url_models import UrlRequest
from fastapi.responses import RedirectResponse
from fastapi import HTTPException

# Route definition:
@app.get("/r/{short_url}")
async def retrieve_mapping( short_url: str ):
    original_url = get_mapping_services( short_url )
    if not original_url:
        raise HTTPException( status_code = 404, detail = "Not Found!" )
    return RedirectResponse( original_url )

@app.get("/stats/{short_url}")
async def get_clicks( short_url : str ):
    url_link = get_click_counts( short_url )
    if not url_link:
        raise HTTPException( status_code = 404, detail = "No link found")
    return {
        "url": url_link["original_url"],
        "created_at": url_link["created_at"],
        "clicks": url_link["clicks"]
    }

@app.post("/s/shorten")
async def store_mapping( request: UrlRequest ):
   return store_mapping_services( request.url )

