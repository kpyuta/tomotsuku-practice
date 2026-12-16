"""イベント検索（サーバー側）の練習用コードです。

画面から届いた検索条件（params）を読んで、条件に合うイベントだけを返します。

画面からは、次の名前で条件が届きます。
  keyword               … キーワード。スペースで区切ると「全部を含む」検索（例："AI 初心者"）
  search_genre_id_list  … ジャンルの番号。カンマで区切ると「どれかに当てはまる」検索（例："1,4"）

このファイルには、わざと不具合が入っています。test_search.py を実行して確かめてください。
"""

from events_data import EVENTS


def parse_params(params):
    """届いた検索条件を、使いやすい形に直す。"""
    keyword = params.get("keyword", "")
    genre = params.get("genre")

    words = keyword.split(" ")
    genre_ids = [int(genre)] if genre else []
    return {"words": words, "genre_ids": genre_ids}


def search_events(params, events=EVENTS):
    """条件に合うイベントのリストを、開催日の早い順で返す。"""
    cond = parse_params(params)
    result = []
    for event in events:
        text = event["title"] + " " + event["desc"] + " " + event["place"]

        ok_keyword = any(word in text for word in cond["words"])
        ok_genre = not cond["genre_ids"] or event["genre"] in cond["genre_ids"]

        if ok_keyword and ok_genre:
            result.append(event)
    return result
