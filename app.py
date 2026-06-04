"""
Minimal To-Do REST API — sample target project for the AI-DLC × Codex POC.

This is a deliberately small seed app. In the POC you ask Codex
("Using AI-DLC, ...") to extend / harden it through the Inception and
Construction phases, so the AI has real code to reason about.

Run:
    pip install fastapi uvicorn
    uvicorn app:app --reload
"""
from __future__ import annotations

import json
from pathlib import Path
from uuid import uuid4

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

DB_PATH = Path(__file__).parent / "todos.json"
app = FastAPI(title="To-Do API", version="0.1.0")


class TodoIn(BaseModel):
    title: str


class Todo(BaseModel):
    id: str
    title: str
    done: bool = False


def _load() -> list[dict]:
    if DB_PATH.exists():
        return json.loads(DB_PATH.read_text())
    return []


def _save(items: list[dict]) -> None:
    DB_PATH.write_text(json.dumps(items, indent=2))


@app.get("/todos", response_model=list[Todo])
def list_todos() -> list[dict]:
    return _load()


@app.post("/todos", response_model=Todo, status_code=201)
def create_todo(payload: TodoIn) -> dict:
    items = _load()
    todo = {"id": uuid4().hex, "title": payload.title, "done": False}
    items.append(todo)
    _save(items)
    return todo


@app.post("/todos/{todo_id}/complete", response_model=Todo)
def complete_todo(todo_id: str) -> dict:
    items = _load()
    for todo in items:
        if todo["id"] == todo_id:
            todo["done"] = True
            _save(items)
            return todo
    raise HTTPException(status_code=404, detail="todo not found")


@app.delete("/todos/{todo_id}", status_code=204)
def delete_todo(todo_id: str) -> None:
    items = _load()
    new_items = [t for t in items if t["id"] != todo_id]
    if len(new_items) == len(items):
        raise HTTPException(status_code=404, detail="todo not found")
    _save(new_items)