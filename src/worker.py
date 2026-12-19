from urllib.parse import urlparse

from workers import Response, WorkerEntrypoint

from er_logic import handle


class Default(WorkerEntrypoint):
    async def fetch(self, request):
        u = urlparse(request.url)
        body = await request.text() if request.method == "POST" else ""
        status, ctype, text = handle(request.method, u.path, u.query, body.encode())
        return Response(text, status=status, headers={"content-type": ctype})
