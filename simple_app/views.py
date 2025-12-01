from datetime import datetime

from django.http import HttpRequest, HttpResponse


def get_current_datetime(request: HttpRequest) -> HttpResponse:
    """Функция-обработчик, которая возращает текущее время."""
    now = datetime.now()
    html = f"""
        <html>
          <head>
            <title>Title</title>
          </head>
          <body>
            {now}
          </body>
        </html>"""
    return HttpResponse(html)


