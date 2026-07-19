from fastapi import FastAPI, Request, HTTPException, status
from fastapi.responses import JSONResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from fastapi.exceptions import RequestValidationError
from starlette.exceptions import HTTPException as StarletteHTTPException

# --- App setup -------------------------------------------------------------
app = FastAPI()
templates = Jinja2Templates(directory="templates")
app.mount("/static", StaticFiles(directory="static"), name="static")

# --- Site-wide data ----------------------------------------------------------
# These lists/dicts stand in for a database. Every route below just pulls
# from these and hands them to a template. Update these as real content
# (videos, testimonials, etc.) comes in — no template changes needed.

# PLACEHOLDER: only 5 real videos supplied — slot 6 is a placeholder entry.
# Swap "youtube_id" and "description" for real values when ready.
projects: list[dict] = [
    {
        "id": 1,
        "title": "Talent Show Full Event Recap",
        "description": "A full recap of the college talent show, told as a story rather than a straight highlight reel.",
        "youtube_id": "WW1ss0PgBaM",
    },
    {
        "id": 2,
        "title": "Talent Show Auditions — Highlight Reel",
        "description": "Fast-paced highlight reel cut from the talent show audition rounds.",
        "youtube_id": "Xdwv1I5TXUY",
    },
    {
        "id": 3,
        "title": "Departmental Week — Motion Graphic Announcement",
        "description": "Type-driven motion graphics piece announcing departmental week.",
        "youtube_id": "jsLvaYBG36I",
    },
    {
        "id": 4,
        "title": "Sports Event Promo",
        "description": "Promotional edit built to hype up an upcoming sports event.",
        "youtube_id": "kmcYXbjm1z4",
    },
    {
        "id": 5,
        "title": "Cinematic Anticipation Trailer",
        "description": "A trailer-style cinematic edit built to build anticipation ahead of a reveal.",
        "youtube_id": "PXt_wa_wZa8",
    },
    {
        # PLACEHOLDER — replace once the 6th video is ready.
        "id": 6,
        "title": "COMING SOON",
        "description": "Another project is currently in post-production — check back soon.",
        "youtube_id": None,
    },
]

# Pulled from the DML context doc. Update pricing/turnaround here if it changes.
services: list[dict] = [
    {
        "name": "Starter Edit",
        "details": "Up to 10-min video, colour correction, audio cleanup, pacing, 2-day turnaround.",
        "ideal_for": "New YouTubers",
    },
    {
        "name": "Creator Partner",
        "details": "Up to 30-min video, full colour grade, sound design, custom intro/outro, thumbnail, retainer available.",
        "ideal_for": "1K–50K creators scaling content",
    },
    {
        "name": "Brand Story",
        "details": "60–90s brand film, script consultation, full post-production, 2 revision rounds.",
        "ideal_for": "Local brands with a story",
    },
    {
        "name": "Content Bundle",
        "details": "4 short-form edits/month + 1 long-form, consistent aesthetic, monthly strategy check-in.",
        "ideal_for": "Brands building a content machine",
    },
]

# All four platforms confirmed live under the same handle.
socials: list[dict] = [
    {"platform": "Instagram", "url": "https://instagram.com/dmlmedia01"},
    {"platform": "YouTube", "url": "https://youtube.com/@dmlmedia01"},
    {"platform": "TikTok", "url": "https://tiktok.com/@dmlmedia01"},
    {"platform": "Twitter/X", "url": "https://x.com/dmlmedia01"},
]
# PLACEHOLDER: double-check each handle above is spelled/cased exactly as it
# appears on the real profile — platforms sometimes differ slightly.

contact: dict = {
    "email": "dmlmedia08@gmail.com",  # PLACEHOLDER — add real email
    "whatsapp_url": "https://wa.me/2347045375358",
}


# --- Page routes -------------------------------------------------------------
@app.get("/", include_in_schema=False)
def home(request: Request):
    return templates.TemplateResponse(
        request,
        "home.html",
        {"title": "Home", "projects": projects[:3], "socials": socials},
    )
    # Home only teases a few projects (first 3) — the full grid lives on /work.


@app.get("/work", include_in_schema=False)
def work(request: Request):
    return templates.TemplateResponse(
        request,
        "work.html",
        {"title": "Work", "projects": projects, "services": services, "socials": socials},
    )


@app.get("/about", include_in_schema=False)
def about(request: Request):
    return templates.TemplateResponse(
        request, "about.html", {"title": "About", "socials": socials}
    )


@app.get("/contact", include_in_schema=False)
def contact_page(request: Request):
    return templates.TemplateResponse(
        request,
        "contact.html",
        {"title": "Contact", "contact": contact, "socials": socials},
    )


# --- Error handlers ----------------------------------------------------------
# Only ONE handler per exception type actually runs — FastAPI keeps the last
# one registered. So we keep a single, corrected version of each here.

@app.exception_handler(StarletteHTTPException)
def http_exception_handler(request: Request, exc: StarletteHTTPException):
    # Fixed: this used to be wrapped in {} which made it a set, not a string.
    message = exc.detail if exc.detail else "Something went wrong."

    if exc.status_code == status.HTTP_404_NOT_FOUND:
        return templates.TemplateResponse(
            request, "404.html", {"title": "Not Found", "message": message},
            status_code=exc.status_code,
        )

    return templates.TemplateResponse(
        request,
        "error.html",
        {"title": "Error", "status_code": exc.status_code, "message": message},
        status_code=exc.status_code,
    )


@app.exception_handler(RequestValidationError)
def validation_exception_handler(request: Request, exc: RequestValidationError):
    message = "Invalid request. Please check your input and try again."
    return templates.TemplateResponse(
        request,
        "error.html",
        {
            "title": "Invalid Request",
            "status_code": status.HTTP_422_UNPROCESSABLE_ENTITY,
            "message": message,
        },
        status_code=status.HTTP_422_UNPROCESSABLE_ENTITY,
    )