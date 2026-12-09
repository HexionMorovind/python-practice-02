"""Запись ошибок в errors.log (режим append, старые записи сохраняются)."""

from datetime import datetime

LOG_FILE = "errors.log"


def log_error(exc: Exception, message: str) -> None:
    """Дописывает ошибку в errors.log в требуемом формате.

    Формат:
        [YYYY-MM-DD HH:MM:SS] ТипИсключения:
        Описание ошибки.
        Message: пояснение, при какой операции возникла ошибка.
    """
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    entry = (
        f"[{timestamp}] {type(exc).__name__}:\n"
        f"{exc}\n"
        f"Message: {message}\n\n"
    )
    try:
        with open(LOG_FILE, "a", encoding="utf-8") as f:
            f.write(entry)
    except OSError:
        print("Не удалось записать ошибку в errors.log")