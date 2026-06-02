from datetime import date

from sqlalchemy import func, select
from sqlalchemy.ext.asyncio import AsyncSession

from app.cfg import Cfg, cfg
from app.models import Attempt, Question
from app.schema import Row


class Game:
    def __init__(self, settings: Cfg | None = None) -> None:
        self.settings = settings or cfg()

    async def today(self, session: AsyncSession, day: date) -> Question:
        q = await session.scalar(
            select(Question).where(Question.day == day, Question.active.is_(True))
        )
        if q:
            return q

        q = await session.scalar(
            select(Question)
            .where(Question.active.is_(True))
            .order_by(Question.day.desc())
        )
        if not q:
            raise LookupError("No question is seeded")
        return q

    async def tries(self, session: AsyncSession, qid: int, sid: str) -> int:
        return (
            await session.scalar(
                select(func.count())
                .select_from(Attempt)
                .where(Attempt.question_id == qid, Attempt.sid == sid)
            )
            or 0
        )

    async def attempts(
        self, session: AsyncSession, qid: int, sid: str
    ) -> list[Attempt]:
        stmt = (
            select(Attempt)
            .where(Attempt.question_id == qid, Attempt.sid == sid)
            .order_by(Attempt.n.desc())
        )
        return list((await session.scalars(stmt)).all())

    async def best(self, session: AsyncSession, qid: int, sid: str) -> int | None:
        return await session.scalar(
            select(func.min(Attempt.tokens)).where(
                Attempt.question_id == qid,
                Attempt.sid == sid,
                Attempt.correct.is_(True),
            )
        )

    async def board(self, session: AsyncSession, qid: int) -> list[Row]:
        stmt = (
            select(Attempt)
            .where(Attempt.question_id == qid, Attempt.correct.is_(True))
            .order_by(Attempt.sid, Attempt.tokens, Attempt.created)
        )
        rows = {}
        for attempt in (await session.scalars(stmt)).all():
            rows.setdefault(attempt.sid, attempt)

        best_rows = sorted(rows.values(), key=lambda row: (row.tokens, row.created))[
            :25
        ]
        return [
            Row(
                rank=i + 1,
                name=row.name,
                prompt=row.prompt,
                tokens=row.tokens,
                created=row.created,
            )
            for i, row in enumerate(best_rows)
        ]

    def left(self, count: int) -> int:
        return max(self.settings.max_attempts - count, 0)
