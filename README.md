# 🔗 URL Shortener (FastAPI + SQLite)

This is a practice backend project built to demonstrate understanding of core backend engineering concepts, including API design, database interaction, service architecture, and basic system design principles. The goal of this project is not production deployment, but to reinforce how real-world backend systems are structured and how data flows through layered architectures.

## 🧠 Overview

The application is a simple URL shortener service that converts long URLs into short codes. Users can then use these short codes to be redirected back to the original URL. In addition, the system tracks click counts and supports time-based expiration of links, simulating real-world behavior found in services like Bitly.

## ⚙️ Functionalities

- Create a shortened URL from a long URL
- Redirect users from a short URL to the original URL
- Track number of clicks per shortened URL
- Support automatic expiration of URLs using a time-to-live (TTL) system
- Retrieve basic analytics such as creation time and click count for each short URL

## 🧱 Tech Stack

- **Python** – core programming language
- **FastAPI** – web framework for building REST APIs
- **SQLite** – lightweight relational database for persistence
- **Uvicorn** – ASGI server for running the FastAPI application

## 🏗️ Architecture

The project follows a layered backend architecture to separate concerns:

- **Routes Layer (API Layer):** Handles HTTP requests and responses using FastAPI endpoints.
- **Service Layer:** Contains business logic such as URL generation, expiration checks, and click tracking.
- **Repository Layer:** Manages direct interaction with the SQLite database using SQL queries.
- **Database Layer:** Stores URL mappings, timestamps, expiration values, and click counts.

This separation helps mimic real-world backend design patterns and makes the system easier to maintain and extend.

## 🔄 Data Flow

1. A user submits a long URL via a POST request.
2. The service layer generates a unique short code.
3. The repository layer stores the mapping in SQLite.
4. When a short URL is accessed:
   - The system checks if it has expired
   - The click count is incremented
   - The user is redirected to the original URL

## 🚀 Potential Improvements

This project can be extended in several ways to better simulate production-level systems:

- Replace SQLite with PostgreSQL for scalability
- Add Redis caching for faster lookups
- Introduce user authentication and ownership of URLs
- Add rate limiting to prevent abuse
- Implement custom aliases for short URLs
- Build an analytics dashboard for click tracking
- Containerize the application using Docker
- Deploy the service to a cloud provider (AWS, Render, or Railway)
- Add unit and integration tests for reliability

## 🎯 Purpose

This project is a learning exercise designed to demonstrate backend engineering fundamentals such as API development, database design, and system layering. It focuses on understanding how real-world backend services are structured rather than optimizing for production scale or performance.
