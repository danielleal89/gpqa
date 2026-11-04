from datetime import datetime, timedelta, timezone

# Horario de Brasilia (UTC-3, sem horario de verao desde 2019).
BR_TZ = timezone(timedelta(hours=-3), 'BRT')

BR_DATE_FORMAT = '%d/%m/%Y'
BR_DATETIME_FORMAT = '%d/%m/%Y %H:%M'


def now_br():
    """Data/hora atual no fuso de Brasilia (naive, para manter compatibilidade)."""
    return datetime.now(BR_TZ).replace(tzinfo=None)


def today_br():
    return now_br().date()
