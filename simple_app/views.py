from datetime import datetime
from random import choice

from django.http import HttpRequest, HttpResponse, JsonResponse

from simple_app.models import BOOKS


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


def get_books(request: HttpRequest) -> JsonResponse:
    """Получение списка всех книг."""
    return JsonResponse(
        BOOKS,
        safe=False,
        json_dumps_params={"ensure_ascii": False}
    )


def get_random_book(request: HttpRequest) -> JsonResponse:
    """Получение списка всех книг."""
    return JsonResponse(
        choice(BOOKS),
        json_dumps_params={"ensure_ascii": False}
    )
