#!/usr/bin/env python3
"""Receive Notion events for the script request database on a loopback port."""

import argparse
import hashlib
import hmac
import json
import os
import re
import sqlite3
from contextlib import closing
from http import HTTPStatus
from http.server import BaseHTTPRequestHandler, HTTPServer
from pathlib import Path
from uuid import UUID


QUEUE_PARENTS = {
    UUID("425aeb6c-a5a9-81cb-a7ed-cca73fd17f7b"),
    UUID("425aeb6c-a5a9-8180-80c0-000b8eb9f7b8"),
}
MAX_BODY_BYTES = 65536


def queue_event(body, signature, verification_token, database):
    expected = "sha256=" + hmac.new(verification_token, body, hashlib.sha256).hexdigest()
    if not hmac.compare_digest(expected.encode(), signature.encode()):
        return HTTPStatus.FORBIDDEN

    try:
        event = json.loads(body)
        if event["type"] != "page.created" or event["entity"]["type"] != "page":
            return HTTPStatus.NO_CONTENT
        parent = UUID(event["data"]["parent"]["id"])
        event_id = str(UUID(event["id"]))
        page_id = str(UUID(event["entity"]["id"]))
    except (KeyError, ValueError, TypeError, AttributeError):
        return HTTPStatus.BAD_REQUEST

    if parent in QUEUE_PARENTS:
        with closing(sqlite3.connect(database)) as connection, connection:
            connection.execute(
                "INSERT OR IGNORE INTO requests(event_id, page_id) VALUES (?, ?)",
                (event_id, page_id),
            )
    return HTTPStatus.NO_CONTENT


def capture_token(body, token_file):
    try:
        payload = json.loads(body)
        token = payload["verification_token"]
        if set(payload) != {"verification_token"} or not re.fullmatch(
            r"[A-Za-z0-9_-]{16,256}", token
        ):
            return HTTPStatus.BAD_REQUEST
    except (KeyError, ValueError, TypeError):
        return HTTPStatus.BAD_REQUEST
    try:
        descriptor = os.open(token_file, os.O_WRONLY | os.O_CREAT | os.O_EXCL, 0o600)
    except FileExistsError:
        return HTTPStatus.CONFLICT
    with os.fdopen(descriptor, "w", encoding="ascii") as token_output:
        token_output.write(token)
    print("Notion verification request received. Read the local verification-token file.", flush=True)
    return HTTPStatus.NO_CONTENT


class Handler(BaseHTTPRequestHandler):
    timeout = 5

    def log_message(self, format, *args):
        """Keep the private webhook path and request headers out of logs."""

    def do_POST(self):
        try:
            status = self.receive()
        except (OSError, sqlite3.Error):
            status = HTTPStatus.SERVICE_UNAVAILABLE
        self.send_response(status)
        self.send_header("Content-Length", "0")
        self.end_headers()

    def receive(self):
        if not hmac.compare_digest(self.path.encode(), self.server.webhook_path.encode()):
            return HTTPStatus.NOT_FOUND
        try:
            length = int(self.headers.get("Content-Length", "0"))
        except ValueError:
            return HTTPStatus.BAD_REQUEST
        if not 0 < length <= MAX_BODY_BYTES:
            return HTTPStatus.REQUEST_ENTITY_TOO_LARGE
        body = self.rfile.read(length)
        if len(body) != length:
            return HTTPStatus.BAD_REQUEST
        signature = self.headers.get("X-Notion-Signature", "")
        if self.server.bootstrap and not signature:
            return capture_token(body, self.server.token_file)
        if not self.server.token_file.is_file():
            return HTTPStatus.SERVICE_UNAVAILABLE
        return queue_event(
            body, signature, self.server.token_file.read_bytes().strip(), self.server.database
        )


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--state-dir", type=Path, required=True)
    parser.add_argument("--port", type=int, default=8765)
    parser.add_argument("--bootstrap", action="store_true", help="Accept a one-time verification token")
    args = parser.parse_args()
    os.umask(0o077)
    args.state_dir.mkdir(mode=0o700, parents=True, exist_ok=True)
    token_file = args.state_dir / "verification-token"
    path_file = args.state_dir / "webhook-path"
    webhook_path = path_file.read_text(encoding="ascii").strip()
    if not re.fullmatch(r"/notion/[A-Za-z0-9_-]{32,128}", webhook_path):
        parser.error("webhook-path must contain /notion/ followed by a random URL-safe value")
    if not args.bootstrap and not token_file.is_file():
        parser.error("Run in bootstrap mode to capture the verification token first")

    database = args.state_dir / "requests.sqlite3"
    with closing(sqlite3.connect(database)) as connection, connection:
        connection.execute(
            "CREATE TABLE IF NOT EXISTS requests ("
            "event_id TEXT PRIMARY KEY, page_id TEXT NOT NULL UNIQUE, "
            "received_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP)"
        )

    with HTTPServer(("127.0.0.1", args.port), Handler) as server:
        server.webhook_path = webhook_path
        server.bootstrap = args.bootstrap
        server.token_file = token_file
        server.database = database
        print(f"Notion webhook receiver listening on 127.0.0.1:{server.server_port}", flush=True)
        server.serve_forever()


if __name__ == "__main__":
    main()
