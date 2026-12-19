"""Small, local-only example for the FastAPI lessons."""

from time import perf_counter
from typing import Annotated

from fastapi import BackgroundTasks, Depends, FastAPI, HTTPException, Path, Request, WebSocket
from fastapi.responses import JSONResponse, PlainTextResponse
from pydantic import BaseModel
from starlette.websockets import WebSocketDisconnect

app = FastAPI()


class Lesson(BaseModel):
    id: int
    title: str


def get_lessons() -> dict[int, Lesson]:
    return {1: Lesson(id=1, title="Dependency injection")}


Catalog = Annotated[dict[int, Lesson], Depends(get_lessons)]
LessonId = Annotated[int, Path(ge=1)]


class MissingLesson(Exception):
    pass


@app.exception_handler(MissingLesson)
async def missing_lesson(request: Request, exc: MissingLesson):
    return JSONResponse(status_code=404, content={"code": "lesson_missing"})


@app.middleware("http")
async def measure_request(request: Request, call_next):
    start = perf_counter()
    response = await call_next(request)
    response.headers["Server-Timing"] = f"app;dur={(perf_counter() - start) * 1000:.2f}"
    return response


@app.get("/lessons/{lesson_id}")
def read_lesson(lesson_id: LessonId, catalog: Catalog) -> Lesson:
    if lesson_id not in catalog:
        raise MissingLesson()
    return catalog[lesson_id]


@app.get("/titles", response_class=PlainTextResponse)
def titles(catalog: Catalog) -> str:
    return "\n".join(lesson.title for lesson in catalog.values())


def record_view(lesson_id: int) -> None:
    print(f"Viewed lesson {lesson_id}")


@app.post("/lessons/{lesson_id}/views", status_code=202)
def view(lesson_id: LessonId, catalog: Catalog, tasks: BackgroundTasks):
    if lesson_id not in catalog:
        raise HTTPException(status_code=404, detail="Unknown lesson")
    tasks.add_task(record_view, lesson_id)
    return {"accepted": True}


@app.websocket("/echo")
async def echo(socket: WebSocket):
    await socket.accept()
    try:
        while True:
            message = await socket.receive_text()
            await socket.send_text(message)
    except WebSocketDisconnect:
        return
