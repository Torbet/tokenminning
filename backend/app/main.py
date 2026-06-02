from contextlib import asynccontextmanager
from datetime import date

from fastapi import Depends, FastAPI, HTTPException, Query
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.ext.asyncio import AsyncSession

from app.cfg import cfg
from app.db import db, init_db
from app.game import Game
from app.judge import Judge, JudgeDown
from app.models import Attempt
from app.schema import AttemptIn, AttemptOut, BoardOut, QuestionOut
from app.seed import Seeder
from app.text import Text

game = Game()
judge = Judge()
seeder = Seeder()
text = Text()


@asynccontextmanager
async def life(app: FastAPI):
    await init_db()
    async for session in db():
        await seeder.seed(session)
    yield


app = FastAPI(title="Tokenminning", lifespan=life)

app.add_middleware(
    CORSMiddleware,
    allow_origins=[cfg().web_origin],
    allow_origin_regex=r"^http://(localhost|127\.0\.0\.1):\d+$",
    allow_credentials=False,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/api/health")
async def health() -> dict[str, str]:
    return {"ok": "true"}


@app.get("/api/question", response_model=QuestionOut)
async def question(
    sid: str = Query(default=""), session: AsyncSession = Depends(db)
) -> QuestionOut:
    q = await game.today(session, date.today())
    count = await game.tries(session, q.id, sid) if sid else 0
    prior = await game.attempts(session, q.id, sid) if sid else []
    player_best = await game.best(session, q.id, sid) if sid else None
    return QuestionOut(
        id=q.id,
        day=q.day,
        text=q.text,
        tries=count,
        left=game.left(count),
        best=player_best,
        attempts=[
            AttemptOut(
                n=row.n,
                prompt=row.prompt,
                tokens=row.tokens,
                reply=row.reply,
                correct=row.correct,
                left=game.left(row.n),
                best=player_best,
            )
            for row in prior
        ],
    )


@app.post("/api/attempt", response_model=AttemptOut)
async def attempt(data: AttemptIn, session: AsyncSession = Depends(db)) -> AttemptOut:
    q = await game.today(session, date.today())
    count = await game.tries(session, q.id, data.sid)
    if game.left(count) <= 0:
        raise HTTPException(status_code=429, detail="No attempts left today")

    try:
        reply = await judge.ask(data.prompt)
    except JudgeDown as exc:
        raise HTTPException(status_code=503, detail=str(exc)) from exc

    score = text.tokens(data.prompt)
    correct = text.ok(reply, q.answers)
    row = Attempt(
        question_id=q.id,
        sid=data.sid,
        name=data.name.strip()[:32],
        n=count + 1,
        prompt=data.prompt.strip(),
        tokens=score,
        reply=reply,
        correct=correct,
    )
    session.add(row)
    await session.commit()

    new_best = await game.best(session, q.id, data.sid)
    return AttemptOut(
        n=row.n,
        prompt=row.prompt,
        tokens=score,
        reply=reply,
        correct=correct,
        left=game.left(count + 1),
        best=new_best,
    )


@app.get("/api/board", response_model=BoardOut)
async def leaderboard(session: AsyncSession = Depends(db)) -> BoardOut:
    q = await game.today(session, date.today())
    return BoardOut(rows=await game.board(session, q.id))
