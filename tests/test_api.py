import base64
import io
import os

import pytest
from fastapi.testclient import TestClient
from PIL import Image
from sqlalchemy import create_engine
from sqlalchemy.pool import StaticPool

import rebus.catalogue
from rebus.api import create_app
from rebus.catalogue import CATALOGUE_PATH, load_catalogue
from rebus.compose import compose
from rebus.db import Base
from rebus.engine import RebusError, _repository_catalogue, analyze
from rebus.plan import ImageSegment, TextSegment

DATA_URL_PREFIX = "data:image/png;base64,"


@pytest.fixture
def engine():
    url = os.environ.get("TEST_DATABASE_URL")
    if url:
        engine = create_engine(url)
        Base.metadata.drop_all(engine)
    else:
        # One shared connection, or each session would see its own empty database.
        engine = create_engine(
            "sqlite://",
            connect_args={"check_same_thread": False},
            poolclass=StaticPool,
        )
    yield engine
    engine.dispose()


@pytest.fixture
def client(engine):
    with TestClient(create_app(engine)) as client:
        yield client


def register(client, username):
    return client.post("/users", json={"username": username})


def login(client, username):
    register(client, username)
    token = client.post("/sessions", json={"username": username}).json()["token"]
    return {"Authorization": f"Bearer {token}"}


def decode(data_url):
    assert data_url.startswith(DATA_URL_PREFIX)
    png = base64.b64decode(data_url.removeprefix(DATA_URL_PREFIX))
    with Image.open(io.BytesIO(png)) as image:
        assert image.format == "PNG"
        return image.convert("RGB")


def test_register_returns_user_with_lowercased_name(client):
    response = register(client, "  Simon ")

    assert response.status_code == 201
    body = response.json()
    assert body["username"] == "simon"
    assert set(body) == {"id", "username", "created_at"}


def test_register_rejects_taken_name_whatever_its_case(client):
    register(client, "simon")

    response = register(client, "SIMON")

    assert response.status_code == 409
    assert response.json()["detail"] == "Ce nom d'utilisateur est déjà pris."


@pytest.mark.parametrize("username", ["", "ab", "a" * 33, "si mon", "simon!", 42])
def test_register_rejects_invalid_name(client, username):
    response = register(client, username)

    assert response.status_code == 422


def test_login_returns_token_and_user(client):
    user = register(client, "simon").json()

    response = client.post("/sessions", json={"username": "Simon"})

    assert response.status_code == 201
    assert response.json()["user"] == user
    assert len(response.json()["token"]) >= 32


def test_login_rejects_unknown_user(client):
    response = client.post("/sessions", json={"username": "inconnu"})

    assert response.status_code == 401
    assert response.json()["detail"] == "Utilisateur inconnu."


def test_me_returns_logged_in_user(client):
    headers = login(client, "simon")

    response = client.get("/users/me", headers=headers)

    assert response.status_code == 200
    assert response.json()["username"] == "simon"


@pytest.mark.parametrize(
    "headers",
    [{}, {"Authorization": "Bearer faux"}, {"Authorization": "Basic abc"}],
)
def test_protected_routes_require_valid_token(client, headers):
    login(client, "simon")

    responses = [
        client.get("/users/me", headers=headers),
        client.get("/users/me/history", headers=headers),
        client.post("/rebus", json={"sentence": "j'ai lu"}, headers=headers),
        client.delete("/sessions", headers=headers),
    ]

    for response in responses:
        assert response.status_code == 401
        assert response.json()["detail"] == "Connexion requise."


def test_logout_invalidates_token(client):
    headers = login(client, "simon")

    response = client.delete("/sessions", headers=headers)

    assert response.status_code == 204
    assert client.get("/users/me", headers=headers).status_code == 401


def test_new_login_replaces_previous_token(client):
    first = login(client, "simon")

    second = login(client, "simon")

    assert client.get("/users/me", headers=first).status_code == 401
    assert client.get("/users/me", headers=second).status_code == 200


def test_generate_returns_composition_of_engine_plan(client):
    headers = login(client, "simon")
    expected = compose(
        [ImageSegment(CATALOGUE_PATH.parent / "images" / "chat.png"), TextSegment("lu")]
    )

    response = client.post("/rebus", json={"sentence": "chat lu"}, headers=headers)

    assert response.status_code == 201
    body = response.json()
    assert body["sentence"] == "chat lu"
    assert body["corrected"] is None
    image = decode(body["image"])
    assert image.size == expected.size
    assert image.tobytes() == expected.tobytes()


def test_generate_returns_construction_steps(client):
    headers = login(client, "simon")
    chat = {
        "kind": "exact",
        "text": None,
        "word": "chat",
        "units": ["ʃa"],
        "word_units": ["ʃa"],
        "approximations": [],
    }
    lu = {
        "kind": "text",
        "text": "lu",
        "word": None,
        "units": ["ly"],
        "word_units": None,
        "approximations": [],
    }

    response = client.post("/rebus", json={"sentence": "chat lu"}, headers=headers)

    assert response.json()["steps"] == {
        "phonemes": ["ʃ", "a", "l", "y"],
        "units": [
            {"phonemes": "ʃa", "spelling": "cha"},
            {"phonemes": "ly", "spelling": "lu"},
        ],
        "direct": [chat, lu],
        "approximate": [chat, lu],
    }


def test_steps_show_approximation_only_in_approximate_plan(client):
    headers = login(client, "simon")

    response = client.post(
        "/rebus", json={"sentence": "liste ne contient que moi"}, headers=headers
    )

    steps = response.json()["steps"]
    assert steps["direct"][0] == {
        "kind": "text",
        "text": "list",
        "word": None,
        "units": ["list"],
        "word_units": None,
        "approximations": [],
    }
    assert steps["approximate"][0] == {
        "kind": "approximate",
        "text": None,
        "word": "lit",
        "units": ["list"],
        "word_units": ["li"],
        "approximations": ["coda ignorée"],
    }
    assert [segment["kind"] for segment in steps["direct"]] == [
        "text",
        "exact",
        "exact",
        "text",
        "exact",
        "exact",
    ]


def test_generate_returns_corrected_sentence(client):
    headers = login(client, "simon")

    response = client.post("/rebus", json={"sentence": "ca va"}, headers=headers)

    assert response.json()["corrected"] == "ça va"


@pytest.mark.parametrize("sentence", ["a" * 1001, "?!..."])
def test_generate_reports_engine_error_without_saving(client, sentence):
    headers = login(client, "simon")
    with pytest.raises(RebusError) as engine_error:
        analyze(sentence)

    response = client.post("/rebus", json={"sentence": sentence}, headers=headers)

    assert response.status_code == 422
    assert response.json()["detail"] == str(engine_error.value)
    assert client.get("/users/me/history", headers=headers).json() == []


def test_history_lists_own_sentences_newest_first(client):
    simon = login(client, "simon")
    flo = login(client, "flo")
    for sentence in ["j'ai lu", "chapeau", "j'ai lu"]:
        client.post("/rebus", json={"sentence": sentence}, headers=simon)
    client.post("/rebus", json={"sentence": "lapin"}, headers=flo)

    response = client.get("/users/me/history", headers=simon)

    assert response.status_code == 200
    entries = response.json()
    assert [entry["sentence"] for entry in entries] == ["j'ai lu", "chapeau", "j'ai lu"]
    assert set(entries[0]) == {"id", "sentence", "created_at"}
    assert [
        entry["sentence"]
        for entry in client.get("/users/me/history", headers=flo).json()
    ] == ["lapin"]


def test_history_entry_matches_generated_rebus(client):
    headers = login(client, "simon")

    generated = client.post(
        "/rebus", json={"sentence": "chapeau"}, headers=headers
    ).json()

    (entry,) = client.get("/users/me/history", headers=headers).json()
    assert entry == {key: generated[key] for key in ("id", "sentence", "created_at")}


def test_history_is_paginated(client):
    headers = login(client, "simon")
    for sentence in ["un", "deux", "trois", "quatre"]:
        client.post("/rebus", json={"sentence": sentence}, headers=headers)

    response = client.get(
        "/users/me/history", params={"limit": 2, "offset": 1}, headers=headers
    )

    assert [entry["sentence"] for entry in response.json()] == ["trois", "deux"]


@pytest.mark.parametrize("params", [{"limit": 0}, {"limit": 201}, {"offset": -1}])
def test_history_rejects_invalid_pagination(client, params):
    headers = login(client, "simon")

    response = client.get("/users/me/history", params=params, headers=headers)

    assert response.status_code == 422


def test_app_refuses_to_start_with_invalid_catalogue(engine, tmp_path, monkeypatch):
    path = tmp_path / "catalogue.csv"
    path.write_text(
        "mot,image,illustration,source,prononciation\n,,,,\nchat,chat.jpg,,,\n",
        encoding="utf-8",
    )
    monkeypatch.setattr(rebus.catalogue, "CATALOGUE_PATH", path)
    _repository_catalogue.cache_clear()
    with pytest.raises(RebusError) as catalogue_error:
        load_catalogue(path)

    with pytest.raises(RebusError) as startup_error, TestClient(create_app(engine)):
        pass

    assert str(startup_error.value) == str(catalogue_error.value)


def test_cors_allows_any_origin(client):
    response = client.options(
        "/rebus",
        headers={
            "Origin": "http://localhost:5173",
            "Access-Control-Request-Method": "POST",
            "Access-Control-Request-Headers": "authorization,content-type",
        },
    )

    assert response.status_code == 200
    assert response.headers["access-control-allow-origin"] == "*"
