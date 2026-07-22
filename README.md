# DML Videography Portfolio

## Overview
A personal videography portfolio site for Oluwademilade Faminu (@dmlmedia01), solving the problem of showcasing editing work, services, and contact info through a single deployable web app rather than a static page — built with FastAPI so project data can eventually be managed dynamically instead of hardcoded.

## Tech Stack & Hardware
* **Language:** Python (backend), HTML/CSS/JavaScript (frontend)
* **Libraries:** FastAPI, Jinja2 (templating), Pydantic (request validation for the project-creation endpoint)
* **Hardware:** N/A — software-only web application

## System Logic
FastAPI serves four main pages (`/`, `/work`, `/about`, `/contact`), each rendered through Jinja2 templates that extend a shared `layout.html` for consistent nav, footer, and theming. Project, service, and social data flow from Python data structures in `main.py` into the templates via route context.

A `POST /projects` endpoint (validated against a Pydantic schema in `schemas.py`) accepts new project submissions and appends them to the in-memory project list — currently non-persistent, since data resets on server restart; a database is planned to make additions permanent.

Two notable design choices:
* **Theme system** — four selectable color themes (Signal, Hacker, Paper, Obsidian) toggled via a `data-theme` attribute on `<html>`, persisted in `localStorage`, and driven entirely by CSS custom properties so no per-component overrides are needed.
* **Resilient video embeds** — some source videos have YouTube embedding disabled per-upload, which silently breaks live `<iframe>` players. Instead, project videos render as clickable thumbnails (pulled from YouTube's public thumbnail API) linking out to the video — works regardless of embed permissions and loads faster than multiple live iframes.

## Setup / How to Run
1. Clone the repository and `cd` into it.
2. Install dependencies: `pip install -r requirements.txt`
3. Run the dev server: `fastapi dev main.py`
4. Visit `http://127.0.0.1:8000` in your browser.

Live deployment: `https://dml-portfolio-5q4z.onrender.com` (hosted free on Render, redeploys automatically on push to `main`).
