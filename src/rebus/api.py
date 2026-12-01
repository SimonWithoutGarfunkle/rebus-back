import base64
import io
import secrets
from collections.abc import AsyncIterator, Iterator
from contextlib import asynccontextmanager
from datetime import datetime
from typing import Annotated, Literal

from fastapi import Depends, FastAPI, HTTPException, Query, Request, Response, status
from fastapi.middleware.cors import CORSMiddleware
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer
from pydantic import BaseModel, ConfigDict, Field, field_validator
from sqlalchemy import select
from sqlalchemy.engine import Engine
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session, sessionmaker

from rebus.compose import compose
from rebus.db import (
    USERNAME_MAX_LENGTH,
    Base,
    HistoryEntry,
    User,
    database_engine,
)
from rebus.engine import (
    Analysis,
    RebusError,
    _repository_catalogue,
    _repository_corrections,
    analyze,
    spell,
)
from rebus.plan import TextSegment

USERNAME_PATTERN = r"^[a-z0-9_.-]+$"


class Credentials(BaseModel):
    username: str = Field(
        min_length=3, max_length=USERNAME_MAX_LENGTH, pattern=USERNAME_PATTERN
    )

    @field_validator("username", mode="before")
    @classmethod
    def normalize(cls, value: object) -> object:
        # "Simon" and "simon " are the same user.
        return value.strip().lower() if isinstance(value, str) else value


class UserOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    username: str
    created_at: datetime


class SessionOut(BaseModel):
    token: str
    user: UserOut


class RebusIn(BaseModel):
    sentence: str


class UnitOut(BaseModel):
    phonemes: str
    spelling: str = Field(description="Graphie simplifiée, celle des segments texte")


class SegmentOut(BaseModel):
    kind: Literal["text", "exact", "approximate"]
    text: str | None = Field(description="Texte affiché, pour un segment texte")
    word: str | None = Field(description="Mot du catalogue, pour une image")
    units: list[str] = Field(description="Unités sonores de la phrase couvertes")
    word_units: list[str] | None = Field(description="Unités sonores du mot de l'image")
    approximations: list[str] = Field(
        description="Approximations utilisées (coda ignorée, schwa élidé)"
    )


class StepsOut(BaseModel):
    phonemes: list[str]
    units: list[UnitOut]
    direct: list[SegmentOut] = Field(
        description="Plan avec le dictionnaire direct seul, sans approximation"
    )
    approximate: list[SegmentOut] = Field(
        description="Plan avec le dictionnaire approximatif, celui de l'image"
    )


class RebusOut(BaseModel):
    id: int
    sentence: str
    corrected: str | None = Field(
        description="La phrase telle que lue par le moteur, si des fautes ont été "
        "corrigées"
    )
    created_at: datetime
    image: str = Field(description="Le rébus en PNG, sous forme de data URL")
    steps: StepsOut = Field(description="Les étapes de construction du rébus")


class HistoryEntryOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    sentence: str
    created_at: datetime


def steps(analysis: Analysis, direct: Analysis) -> StepsOut:
    return StepsOut(
        phonemes=analysis.phonemes,
        units=[
            UnitOut(phonemes="".join(unit), spelling=spell(unit))
            for unit in analysis.units
        ],
        direct=_segments(direct),
        approximate=_segments(analysis),
    )


def _segments(analysis: Analysis) -> list[SegmentOut]:
    return [
        SegmentOut(
            kind="text" if word is None else "approximate" if kinds else "exact",
            text=segment.text if isinstance(segment, TextSegment) else None,
            word=word,
            units=["".join(analysis.units[index]) for index in covered],
            word_units=(
                None if word_units is None else ["".join(unit) for unit in word_units]
            ),
            approximations=list(kinds),
        )
        for segment, word, kinds, covered, word_units in zip(
            analysis.plan,
            analysis.words,
            analysis.kinds,
            analysis.coverage,
            analysis.word_units,
            strict=True,
        )
    ]


def get_session(request: Request) -> Iterator[Session]:
    with request.app.state.sessionmaker() as session:
        yield session


DbSession = Annotated[Session, Depends(get_session)]
bearer = HTTPBearer(auto_error=False)


def current_user(
    session: DbSession,
    credentials: Annotated[HTTPAuthorizationCredentials | None, Depends(bearer)],
) -> User:
    user = (
        None
        if credentials is None
        else session.scalar(select(User).where(User.token == credentials.credentials))
    )
    if user is None:
        raise HTTPException(
            status.HTTP_401_UNAUTHORIZED,
            "Connexion requise.",
            headers={"WWW-Authenticate": "Bearer"},
        )
    return user


CurrentUser = Annotated[User, Depends(current_user)]


def create_app(engine: Engine | None = None) -> FastAPI:
    engine = engine or database_engine()

    @asynccontextmanager
    async def lifespan(app: FastAPI) -> AsyncIterator[None]:
        Base.metadata.create_all(engine)
        # Fails fast on an invalid catalogue, and loads eSpeak before the first
        # request rather than during it.
        _repository_catalogue()
        _repository_corrections()
        analyze("rébus")
        yield

    app = FastAPI(title="Rébus", lifespan=lifespan)
    app.state.sessionmaker = sessionmaker(engine)
    # Tokens travel in a header, not in cookies: any origin may call the API.
    app.add_middleware(
        CORSMiddleware, allow_origins=["*"], allow_methods=["*"], allow_headers=["*"]
    )

    @app.post("/users", status_code=status.HTTP_201_CREATED)
    def register(body: Credentials, session: DbSession) -> UserOut:
        user = User(username=body.username)
        session.add(user)
        try:
            session.commit()
        except IntegrityError as error:
            raise HTTPException(
                status.HTTP_409_CONFLICT, "Ce nom d'utilisateur est déjà pris."
            ) from error
        return UserOut.model_validate(user)

    @app.post("/sessions", status_code=status.HTTP_201_CREATED)
    def login(body: Credentials, session: DbSession) -> SessionOut:
        user = session.scalar(select(User).where(User.username == body.username))
        if user is None:
            raise HTTPException(status.HTTP_401_UNAUTHORIZED, "Utilisateur inconnu.")
        user.token = secrets.token_urlsafe(32)
        session.commit()
        return SessionOut(token=user.token, user=UserOut.model_validate(user))

    @app.delete("/sessions", status_code=status.HTTP_204_NO_CONTENT)
    def logout(user: CurrentUser, session: DbSession) -> Response:
        user.token = None
        session.commit()
        return Response(status_code=status.HTTP_204_NO_CONTENT)

    @app.get("/users/me")
    def me(user: CurrentUser) -> UserOut:
        return UserOut.model_validate(user)

    @app.post("/rebus", status_code=status.HTTP_201_CREATED)
    def generate(body: RebusIn, user: CurrentUser, session: DbSession) -> RebusOut:
        try:
            analysis = analyze(body.sentence)
            direct = analyze(body.sentence, approximate=False)
        except RebusError as error:
            raise HTTPException(
                status.HTTP_422_UNPROCESSABLE_CONTENT, str(error)
            ) from error
        buffer = io.BytesIO()
        compose(analysis.plan).save(buffer, format="PNG")
        entry = HistoryEntry(user_id=user.id, sentence=body.sentence)
        session.add(entry)
        session.commit()
        data = base64.b64encode(buffer.getvalue()).decode("ascii")
        return RebusOut(
            id=entry.id,
            sentence=entry.sentence,
            corrected=analysis.corrected,
            created_at=entry.created_at,
            image=f"data:image/png;base64,{data}",
            steps=steps(analysis, direct),
        )

    @app.get("/users/me/history")
    def history(
        user: CurrentUser,
        session: DbSession,
        limit: Annotated[int, Query(ge=1, le=200)] = 50,
        offset: Annotated[int, Query(ge=0)] = 0,
    ) -> list[HistoryEntryOut]:
        entries = session.scalars(
            select(HistoryEntry)
            .where(HistoryEntry.user_id == user.id)
            .order_by(HistoryEntry.created_at.desc(), HistoryEntry.id.desc())
            .limit(limit)
            .offset(offset)
        )
        return [HistoryEntryOut.model_validate(entry) for entry in entries]

    return app
