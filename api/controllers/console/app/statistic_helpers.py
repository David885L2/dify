from datetime import datetime
from typing import Optional

import pytz
from flask_restful import reqparse  # type: ignore

from libs.helper import DatetimeString


def parse_date_range(account_timezone: str) -> tuple[Optional[datetime], Optional[datetime]]:
    """Parse start/end query args and convert to UTC datetimes.

    Returns (start_utc, end_utc) — either may be None when the arg is absent.
    """
    parser = reqparse.RequestParser()
    parser.add_argument("start", type=DatetimeString("%Y-%m-%d %H:%M"), location="args")
    parser.add_argument("end", type=DatetimeString("%Y-%m-%d %H:%M"), location="args")
    args = parser.parse_args()

    timezone = pytz.timezone(account_timezone)
    utc_timezone = pytz.utc

    start_utc: Optional[datetime] = None
    end_utc: Optional[datetime] = None

    if args["start"]:
        start_datetime = datetime.strptime(args["start"], "%Y-%m-%d %H:%M")
        start_datetime = start_datetime.replace(second=0)
        start_utc = timezone.localize(start_datetime).astimezone(utc_timezone)

    if args["end"]:
        end_datetime = datetime.strptime(args["end"], "%Y-%m-%d %H:%M")
        end_datetime = end_datetime.replace(second=0)
        end_utc = timezone.localize(end_datetime).astimezone(utc_timezone)

    return start_utc, end_utc


def apply_date_range_filter(
    sql_query: str,
    arg_dict: dict,
    start_utc: Optional[datetime],
    end_utc: Optional[datetime],
    *,
    created_at_column: str = "created_at",
) -> str:
    """Append ``AND created_at >= :start`` / ``AND created_at < :end`` clauses.

    Mutates *arg_dict* in-place and returns the updated SQL string.
    """
    if start_utc is not None:
        sql_query += f" AND {created_at_column} >= :start"
        arg_dict["start"] = start_utc

    if end_utc is not None:
        sql_query += f" AND {created_at_column} < :end"
        arg_dict["end"] = end_utc

    return sql_query
