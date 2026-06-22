# asgi_app.py — minimal raw ASGI application
#
# ASGI spec: an async callable(scope, receive, send) -> None
#   scope   — dict describing the connection (type, method, path, headers, etc.)
#   receive — async callable; awaited to get the next incoming event (body chunks, etc.)
#   send    — async callable; awaited to send outgoing events (response start, body)
#
# Run with uvicorn (async event-loop server, analogous to async Unicorn):
#   uvicorn asgi_app:app --workers 2 --host 127.0.0.1 --port 8001


async def app(scope, receive, send):
    if scope["type"] != "http":
        return  # ignore lifespan / websocket scopes for this demo

    method = scope["method"]
    path   = scope.get("path", "/")
    body   = f"[ASGI] {method} {path}\n".encode()

    await send({
        "type": "http.response.start",
        "status": 200,
        "headers": [
            [b"content-type",   b"text/plain"],
            [b"content-length", str(len(body)).encode()],
        ],
    })
    await send({
        "type": "http.response.body",
        "body": body,
    })
