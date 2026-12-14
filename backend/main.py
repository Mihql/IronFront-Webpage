from pathlib import Path

from fastapi.staticfiles import StaticFiles

from fastapi.responses import FileResponse

from fastapi import FastAPI, HTTPException



from schemas import Unit




BASE_DIR = Path(__file__).resolve().parent.parent
FRONTEND_DIR = BASE_DIR / "frontend"
# Path	Handles filesystem paths
# StaticFiles	Serves CSS, images and other static assets
# FileResponse	Returns a file as an HTTP response









app = FastAPI(
    title="Iron front api",
    version="0.1.0"
)









app.mount(
    "/static",
    StaticFiles(directory=FRONTEND_DIR),
    name="static"
)
# This makes your frontend files accessible through URLs.








#fast api
@app.get("/api/health")
def health_check():
    return {"status": "online"}

# /api/health	200 OK	Your endpoint works
# /favicon.ico	404 Not Found	Browser couldn't find a website icon
# /docs	200 OK	Swagger UI works
# /openapi.json	200 OK	API schema generated successfully
# /redoc	200 OK	ReDoc works








@app.get("/", include_in_schema=False)
def homepage():
    return FileResponse(FRONTEND_DIR / "index.html")

# include_in_schema=False hides this route from 
# Swagger documentation while keeping it accessible in the browser.










# Pydantic, BaseModel and Field

@app.post("api/units")
def create_unit(unit):
    return unit
# GET vs POST
# GET	POST
# Retrieves information	Submits information
# Usually uses path or query parameters	Usually uses a request body
# GET /api/health	POST /api/units


# FastAPI automatically recognizes unit: Unit as a request body model.

# The current endpoint validates and returns the submitted data. It doesn't save anything yet.









sample_unit = {
    3: "name"
}
# HTTPException

@app.get("api/unit/3", response_model=Unit) # {unitid}
def get_unit(unitid):

    if sample_unit is None:
        raise HTTPException(status_code=404, )

    return sample_unit












































from typing import Literal

from fastapi import Cookie, Response
































@app.post("/api/theme/{theme}")
def set_theme(theme: Literal["light", "dark"], response: Response):
    response.set_cookie(key="theme", value=theme, max_age=3600)
    return {"theme": theme}


@app.get("/api/theme")
def get_theme(theme: str = Cookie(default="light")):
    return {"theme": theme}