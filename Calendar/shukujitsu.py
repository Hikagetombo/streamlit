"""日本の祝祭日一覧を取得するモジュール（Calendar/shukujitsu.js からの移植）。"""

from __future__ import annotations

from datetime import date, timedelta
from typing import Callable

STR_FURIKAE = "振替休日"
DATE_FURIKAE = date(1973, 4, 12)
STR_KOKUMIN = "国民の休日"
DATE_KOKUMIN = date(1985, 12, 27)


def _js_weekday(d: date) -> int:
    """JavaScript の Date.getDay() と同じ曜日番号 (0:日曜 ～ 6:土曜) を返す。"""
    return (d.weekday() + 1) % 7


def _format_date(d: date) -> str:
    """キーに使用する文字列 (yyyy/MM/dd) を返す。"""
    return f"{d.year}/{d.month:02d}/{d.day:02d}"


def _get_nth_weekday_day(year: int, month: int, count: int, day_of_week: int) -> int:
    """指定年月の第 count 回目の day_of_week (0:日曜 ～ 6:土曜) の日 (1〜31) を返す。"""
    first_day = date(year, month, 1)
    days = day_of_week - _js_weekday(first_day) + 1
    days += count * 7 if days < 1 else (count - 1) * 7
    return days


def _get_syunbun_day(year: int) -> int:
    """春分の日の日付（日）を返す。"""
    surplus = year % 4
    day = 20

    if 1800 <= year <= 1827:
        day = 21
    elif 1828 <= year <= 1859:
        day = 20 if surplus < 1 else 21
    elif 1860 <= year <= 1891:
        day = 20 if surplus < 2 else 21
    elif 1892 <= year <= 1899:
        day = 20 if surplus < 3 else 21
    elif 1900 <= year <= 1923:
        day = 21 if surplus < 3 else 22
    elif 1924 <= year <= 1959:
        day = 21
    elif 1960 <= year <= 1991:
        day = 20 if surplus < 1 else 21
    elif 1992 <= year <= 2023:
        day = 20 if surplus < 2 else 21
    elif 2024 <= year <= 2055:
        day = 20 if surplus < 3 else 21
    elif 2056 <= year <= 2091:
        day = 20
    elif 2092 <= year <= 2099:
        day = 19 if surplus < 1 else 20
    elif 2100 <= year <= 2123:
        day = 20 if surplus < 1 else 21
    elif 2124 <= year <= 2155:
        day = 20 if surplus < 2 else 21
    elif 2156 <= year <= 2187:
        day = 20 if surplus < 3 else 21
    elif 2188 <= year <= 2199:
        day = 20

    return day


def _get_syuubun_day(year: int) -> int:
    """秋分の日の日付（日）を返す。"""
    surplus = year % 4
    day = 23

    if 1800 <= year <= 1823:
        day = 23 if surplus < 2 else 24
    elif 1824 <= year <= 1851:
        day = 23 if surplus < 3 else 24
    elif 1852 <= year <= 1887:
        day = 23
    elif 1888 <= year <= 1899:
        day = 22 if surplus < 1 else 23
    elif 1900 <= year <= 1919:
        day = 23 if surplus < 1 else 24
    elif 1920 <= year <= 1947:
        day = 23 if surplus < 2 else 24
    elif 1948 <= year <= 1979:
        day = 23 if surplus < 3 else 24
    elif 1980 <= year <= 2011:
        day = 23
    elif 2012 <= year <= 2043:
        day = 22 if surplus < 1 else 23
    elif 2044 <= year <= 2075:
        day = 22 if surplus < 2 else 23
    elif 2076 <= year <= 2099:
        day = 22 if surplus < 3 else 23
    elif 2100 <= year <= 2103:
        day = 23 if surplus < 3 else 24
    elif 2104 <= year <= 2139:
        day = 23
    elif 2140 <= year <= 2167:
        day = 22 if surplus < 1 else 23
    elif 2168 <= year <= 2199:
        day = 22 if surplus < 2 else 23

    return day


_DAY_RESOLVERS: dict[str, Callable[[int], int]] = {
    "setSyunbun": _get_syunbun_day,
    "setSyuubun": _get_syuubun_day,
}

# [開始年, 終了年, 月, 日(数値 / [第N週目, 曜日] / 関数名), 祝祭日名]
_HOLIDAYS: list[tuple[int, int, int, int | list[int] | str, str]] = [
    (1874, 1948, 1, 1, "四方節"),
    (1949, 9999, 1, 1, "元日"),
    (1874, 1948, 1, 3, "元始祭"),
    (1874, 1948, 1, 5, "新年宴会"),
    (1949, 1999, 1, 15, "成人の日"),
    (2000, 9999, 1, [2, 1], "成人の日"),
    (1874, 1912, 1, 30, "孝明天皇祭"),
    (1874, 1948, 2, 11, "紀元節"),
    (1967, 9999, 2, 11, "建国記念の日"),
    (2020, 9999, 2, 23, "天皇誕生日"),
    (1989, 1989, 2, 24, "昭和天皇の大喪の礼"),
    (1879, 1948, 3, "setSyunbun", "春季皇霊祭"),
    (1949, 2199, 3, "setSyunbun", "春分の日"),
    (1874, 1948, 4, 3, "神武天皇祭"),
    (1959, 1959, 4, 10, "皇太子・明仁親王の結婚の儀"),
    (1927, 1948, 4, 29, "天長節"),
    (1949, 1988, 4, 29, "天皇誕生日"),
    (1989, 2006, 4, 29, "みどりの日"),
    (2007, 9999, 4, 29, "昭和の日"),
    (2019, 2019, 4, 30, "国民の休日"),
    (2019, 2019, 5, 1, "天皇の即位の日"),
    (2019, 2019, 5, 2, "国民の休日"),
    (1949, 9999, 5, 3, "憲法記念日"),
    (2007, 9999, 5, 4, "みどりの日"),
    (1949, 9999, 5, 5, "こどもの日"),
    (1993, 1993, 6, 9, "皇太子・徳仁親王の結婚の儀"),
    (1996, 2002, 7, 20, "海の日"),
    (2003, 2019, 7, [3, 1], "海の日"),
    (2020, 2020, 7, 23, "海の日"),  # 東京オリンピック特例
    (2021, 9999, 7, [3, 1], "海の日"),
    (1913, 1926, 7, 30, "明治天皇祭"),
    (2016, 2019, 8, 11, "山の日"),
    (2020, 2020, 8, 10, "山の日"),  # 東京オリンピック特例
    (2021, 9999, 8, 11, "山の日"),
    (1913, 1926, 8, 31, "天長節"),
    (1966, 2002, 9, 15, "敬老の日"),
    (2003, 9999, 9, [3, 1], "敬老の日"),
    (1874, 1878, 9, 17, "神嘗祭"),
    (1878, 1947, 9, "setSyuubun", "秋季皇霊祭"),
    (1948, 2199, 9, "setSyuubun", "秋分の日"),
    (1966, 1999, 10, 10, "体育の日"),
    (2000, 2019, 10, [2, 1], "体育の日"),
    (2020, 2020, 7, 24, "スポーツの日"),  # 東京オリンピック特例
    (2021, 9999, 10, [2, 1], "スポーツの日"),
    (1873, 1879, 10, 17, "神嘗祭"),
    (2019, 2019, 10, 23, "即位の礼正殿の儀"),
    (1913, 1926, 10, 31, "天長節祝日"),
    (1873, 1911, 11, 3, "天長節"),
    (1927, 1947, 11, 3, "明治節"),
    (1948, 9999, 11, 3, "文化の日"),
    (1990, 1990, 11, 12, "即位の礼正殿の儀"),
    (1873, 1947, 11, 23, "新嘗祭"),
    (1948, 9999, 11, 23, "勤労感謝の日"),
    (1915, 1915, 11, 10, "即位の礼"),
    (1915, 1915, 11, 14, "大嘗祭"),
    (1915, 1915, 11, 16, "大饗第1日"),
    (1928, 1928, 11, 10, "即位の礼"),
    (1928, 1928, 11, 14, "大嘗祭"),
    (1928, 1928, 11, 16, "大饗第1日"),
    (1989, 2018, 12, 23, "天皇誕生日"),
    (1927, 1947, 12, 25, "大正天皇祭"),
]


def _resolve_holiday_date(
    year: int, month: int, date_val: int | list[int] | str
) -> date:
    """祝祭日の定義値から具体的な日付を算出する。"""
    if isinstance(date_val, int):
        day = date_val
    elif isinstance(date_val, list):
        day = _get_nth_weekday_day(year, month, date_val[0], date_val[1])
    elif isinstance(date_val, str):
        resolver = _DAY_RESOLVERS.get(date_val)
        if resolver is None:
            raise ValueError(f"指定の関数が存在しません: {date_val}")
        day = resolver(year)
    else:
        raise TypeError(f"引数のデータ型がおかしいです: {type(date_val).__name__}")

    return date(year, month, day)


def _add_furikae(ret: dict[str, str], target: date) -> None:
    """1973年4月12日以降で日曜日に当たる場合、翌日以降の平日を振替休日として追加する。"""
    if _js_weekday(target) == 0 and target >= DATE_FURIKAE:
        current = target
        while _format_date(current) in ret or _js_weekday(current) == 0:
            current += timedelta(days=1)
        ret[_format_date(current)] = STR_FURIKAE


def _add_kokumin(ret: dict[str, str], target: date) -> None:
    """1985年12月27日以降で祝日と祝日に挟まれた平日を国民の休日として追加する。"""
    two_days_ago = target - timedelta(days=2)
    if _format_date(two_days_ago) in ret and two_days_ago >= DATE_KOKUMIN:
        between = two_days_ago + timedelta(days=1)
        if _js_weekday(between) > 1 and _format_date(between) not in ret:
            ret[_format_date(between)] = STR_KOKUMIN


def get_holidays(year: int | str | None = None) -> dict[str, str]:
    """指定した年の祝祭日一覧を取得する。

    Args:
        year: 取得する年（西暦）。指定されていない場合は今年。

    Returns:
        {"yyyy/MM/dd": "祝祭日名", ...} 形式の辞書（日付昇順）。
    """
    if year is None:
        target_year = date.today().year
    else:
        try:
            target_year = int(year)
        except (TypeError, ValueError):
            target_year = date.today().year

    ret: dict[str, str] = {}

    for start_year, end_year, month, date_val, name in _HOLIDAYS:
        if start_year <= target_year <= end_year:
            holiday_date = _resolve_holiday_date(target_year, month, date_val)
            ret[_format_date(holiday_date)] = name

    for key in sorted(ret.keys()):
        y, m, d = (int(part) for part in key.split("/"))
        current = date(y, m, d)
        _add_furikae(ret, current)
        _add_kokumin(ret, current)

    return dict(sorted(ret.items()))
