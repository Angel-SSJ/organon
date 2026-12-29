# Architecture

Ledgerline is a small internal service that tracks customer orders. It exposes a JSON API over HTTP, applies a few business rules (totals must be positive, a shipped order cannot be cancelled), and stores everything in a single SQLite file. It was written by the platform team in a hurry, so this note is short on purpose.

The code is split into four layers: `api/` handles HTTP and request validation, `services/` holds the business rules, `repositories/` is the only place that talks to the database, and `models/` holds plain data classes. Dependencies point strictly downward, and services never import api. If you need to share a type between the two, it goes in `models/`.

The schema lives in `migrations/` as numbered SQL files that are applied in order. Tests live in `tests/` and run with pytest against an in-memory SQLite database. Nobody has written deployment docs yet; the service is started with `python app.py`.
