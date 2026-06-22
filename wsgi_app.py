# wsgi_app.py — minimal raw WSGI application
#
# WSGI (PEP 3333): a synchronous callable(environ, start_response) -> iterable[bytes]
#   environ        — dict of CGI-style request variables (method, path, headers, etc.)
#   start_response — callable to set the HTTP status + response headers
#
# Run with gunicorn (multi-worker, pre-fork model inspired by Unicorn):
#   gunicorn wsgi_app:app --workers 2 --bind 127.0.0.1:8000


def app(environ, start_response):
    method = environ["REQUEST_METHOD"]
    path   = environ.get("PATH_INFO", "/")

    body = f"[WSGI] {method} {path}\n".encode()

    start_response(
        "200 OK",
        [("Content-Type", "text/plain"), ("Content-Length", str(len(body)))],
    )
    return [body]
