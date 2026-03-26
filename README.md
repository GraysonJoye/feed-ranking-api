# Smart Feed Ranking API

A backend API that ranks content using engagement and recency signals, inspired by how platforms like Pinterest surface relevant content.

## Tech Stack

- Python
- FastAPI
- Pydantic

## Features

- Accepts a list of posts via REST API
- Ranks content based on:
  - likes
  - saves
  - comments
  - recency
- Returns ranked results with calculated scores
- Includes a health check endpoint
- Auto-generated API docs using Swagger

## API Endpoints

- `GET /` → basic status check  
- `GET /health` → service health check  
- `POST /rank-feed` → rank a list of posts  

## Example Request

```json
[
  {
    "id": 1,
    "title": "DIY Kitchen Remodel",
    "likes": 100,
    "saves": 40,
    "comments": 10,
    "created_at": 1
  },
  {
    "id": 2,
    "title": "Healthy Smoothie Recipe",
    "likes": 80,
    "saves": 60,
    "comments": 15,
    "created_at": 2
  }
]