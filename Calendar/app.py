"""日本の祝日一覧を確認するための Streamlit アプリ。"""

from datetime import date, datetime

import pandas as pd
import streamlit as st

from shukujitsu import get_holidays

WEEKDAY_JA = ("月", "火", "水", "木", "金", "土", "日")


def main() -> None:
    st.set_page_config(page_title="日本の祝日確認", page_icon="📅", layout="centered")
    st.title("📅 日本の祝日確認アプリ")
    st.caption("`shukujitsu.js` を Python に移植した `get_holidays` の動作確認用アプリです。")

    today = date.today()
    year = st.number_input(
        "確認したい年（西暦）",
        min_value=1873,
        max_value=2199,
        value=today.year,
        step=1,
    )

    holidays = get_holidays(int(year))

    st.subheader(f"{int(year)}年の祝日一覧（全 {len(holidays)} 件）")

    if holidays:
        rows = []
        for date_str, name in holidays.items():
            dt = datetime.strptime(date_str, "%Y/%m/%d").date()
            rows.append(
                {
                    "日付": date_str,
                    "曜日": WEEKDAY_JA[dt.weekday()],
                    "祝日名": name,
                }
            )
        df = pd.DataFrame(rows)
        st.dataframe(df, width="stretch", hide_index=True)
    else:
        st.info("該当する祝日はありません。")

    st.divider()
    st.subheader("特定の日付の祝日判定")
    target_date = st.date_input(
        "日付を選択してください",
        value=date(int(year), today.month, min(today.day, 28)),
        min_value=date(1873, 1, 1),
        max_value=date(2199, 12, 31),
    )

    target_holidays = get_holidays(target_date.year)
    target_key = target_date.strftime("%Y/%m/%d")
    weekday_str = WEEKDAY_JA[target_date.weekday()]

    if target_key in target_holidays:
        st.success(f"{target_key}（{weekday_str}）は **{target_holidays[target_key]}** です。")
    else:
        st.info(f"{target_key}（{weekday_str}）は祝日ではありません。")


if __name__ == "__main__":
    main()
