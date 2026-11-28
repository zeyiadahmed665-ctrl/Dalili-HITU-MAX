
"""Google Sign-In for Dalili. Needs env vars: GOOGLE_CLIENT_ID and SESSION_SECRET."""

import os
import time
import hmac
import hashlib
import base64
import json

import httpx
from fastapi import APIRouter, Header, HTTPException
from pydantic import BaseModel

router = APIRouter()

TOKENINFO = "https://oauth2.googleapis.com/tokeninfo"
TTL = 30 * 24 * 3600  # Session lasts 30 days


def client_id():
    return os.environ.get("GOOGLE_CLIENT_ID", "").strip()


def _secret():
    secret = os.environ.get("SESSION_SECRET", "").strip()

    if len(secret) < 32:
        raise HTTPException(
            status_code=503,
            detail="Session signing is not configured"
        )

    return secret.encode()


def _b64(data):
    return base64.urlsafe_b64encode(data).rstrip(b"=").decode()


def _unb64(value):
    return base64.urlsafe_b64decode(
        value + "=" * (-len(value) % 4)
    )


def make_token(user):
    body = _b64(
        json.dumps(
            {**user, "exp": int(time.time()) + TTL},
            separators=(",", ":")
        ).encode()
    )

    signature = hmac.new(
        _secret(),
        body.encode(),
        hashlib.sha256
    ).digest()

    return body + "." + _b64(signature)


def read_token(token):
    try:
        body, signature = token.split(".")

        expected_signature = _b64(
            hmac.new(
                _secret(),
                body.encode(),
                hashlib.sha256
            ).digest()
        )

        if not hmac.compare_digest(signature, expected_signature):
            return None

        data = json.loads(_unb64(body))

        if data.get("exp", 0) <= time.time():
            return None

        return data

    except HTTPException:
        raise

    except Exception:
        return None


def verify_google(credential):
    """Validate Google's ID token and verify its audience."""

    cid = client_id()

    if not cid:
        raise HTTPException(
            status_code=503,
            detail="Google sign-in is not configured"
        )

    try:
        response = httpx.get(
            TOKENINFO,
            params={"id_token": credential},
            timeout=8
        )

    except httpx.HTTPError:
        raise HTTPException(
            status_code=502,
            detail="Could not reach Google"
        )

    if response.status_code != 200:
        raise HTTPException(
            status_code=401,
            detail="Invalid Google token"
        )

    data = response.json()

    if data.get("aud") != cid:
        raise HTTPException(
            status_code=401,
            detail="Token is for another app"
        )

    if data.get("iss") not in (
        "accounts.google.com",
        "https://accounts.google.com"
    ):
        raise HTTPException(
            status_code=401,
            detail="Bad issuer"
        )

    if str(data.get("email_verified")).lower() != "true":
        raise HTTPException(
            status_code=401,
            detail="Email not verified"
        )

    try:
        if int(data.get("exp", 0)) <= time.time():
            raise HTTPException(
                status_code=401,
                detail="Token expired"
            )
    except (TypeError, ValueError):
        raise HTTPException(
            status_code=401,
            detail="Invalid token expiration"
        )

    return data


class GReq(BaseModel):
    credential: str


@router.get("/api/auth/config")
def auth_config():
    return {
        "client_id": client_id(),
        "enabled": bool(client_id())
    }


@router.post("/api/auth/google")
def auth_google(request: GReq):
    data = verify_google(request.credential)

    user = {
        "sub": data["sub"],
        "email": data["email"],
        "name": data.get("name") or data["email"].split("@")[0],
        "given_name": data.get("given_name") or "",
        "picture": data.get("picture") or ""
    }

    return {
        "token": make_token(user),
        "user": user
    }


@router.get("/api/me")
def me(authorization: str = Header(default="")):
    token = authorization.replace("Bearer ", "").strip()
    user = read_token(token)

    if not user:
        raise HTTPException(
            status_code=401,
            detail="Not signed in"
        )

    return {
        key: user[key]
        for key in ("sub", "email", "name", "given_name", "picture")
    }
