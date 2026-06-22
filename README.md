# Nginx + WSGI + ASGI Demo

Educational project showing how Nginx reverse-proxies to a WSGI app (gunicorn) and an ASGI app (uvicorn).

```
Browser
  └─► Nginx :8080
        ├─ /wsgi/ ──► gunicorn :8000  (sync, pre-fork workers — WSGI)
        └─ /asgi/ ──► uvicorn  :8001  (async event loop — ASGI)
```

## Key concepts

|           | WSGI                              | ASGI                                |
| --------- | --------------------------------- | ----------------------------------- |
| Spec      | PEP 3333                          | ASGI spec                           |
| Callable  | `app(environ, start_response)`  | `async app(scope, receive, send)` |
| I/O model | Synchronous                       | Asynchronous                        |
| Server    | gunicorn (pre-fork, like Unicorn) | uvicorn (asyncio event loop)        |

## Setup

```bash
python3.10 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

## Run

**Terminal 1 — WSGI (gunicorn)**

```bash
source venv/bin/activate
gunicorn wsgi_app:app --workers 2 --bind 127.0.0.1:8000
```

**Terminal 2 — ASGI (uvicorn)**

```bash
source venv/bin/activate
uvicorn asgi_app:app --workers 2 --host 127.0.0.1 --port 8001
```

**Terminal 3 — Nginx**

```bash
nginx -c $(pwd)/nginx.conf          # start
nginx -c $(pwd)/nginx.conf -s reload  # reload config
nginx -c $(pwd)/nginx.conf -s stop    # stop
```

## Test

```bash
curl http://localhost:8080/wsgi/hello   # → [WSGI] GET /hello
curl http://localhost:8080/asgi/hello   # → [ASGI] GET /hello
```

With the above setup in 3 terminals, it is interesting to test that Nginx, open on port 8080, forwards (reverse-proxies) the request to the WSGI and ASGI servers, on ports 8000 and 8001 respectively.

## How it works

**gunicorn (WSGI):** Forks N worker processes at startup (pre-fork, same as Ruby's Unicorn). Each worker runs a blocking HTTP loop. Master monitors and restarts crashed workers.

**uvicorn (ASGI):** Runs an asyncio event loop per worker. A single thread handles many concurrent connections via `await`. With `--workers` it uses the same pre-fork strategy as gunicorn.

**Nginx:** Terminates client connections, load-balances across upstream workers, and forwards real client IP via `X-Forwarded-For`.

## Files

```
.
├── wsgi_app.py      # raw WSGI callable
├── asgi_app.py      # raw ASGI callable
├── nginx.conf       # Nginx reverse proxy config
├── requirements.txt
├── .gitignore
└── venv/            # Python 3.10 virtualenv (git-ignored)
```
