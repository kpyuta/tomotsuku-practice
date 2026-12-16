"""search.py の確認用テストです。

実行のしかた（python フォルダの中で）：
    python test_search.py

○ が通ったテスト、× が失敗したテストです。全部 ○ になれば完成です。
テストの中身は「こう動いてほしい」という仕様です。テストは書き換えず、search.py を直してください。
"""

from search import search_events


def ids(params):
    return [e["id"] for e in search_events(params)]


def test_条件なしなら全部出る():
    assert ids({}) == [1, 2, 3, 4, 5, 6, 7, 8]


def test_キーワード1つで絞れる():
    assert ids({"keyword": "交流会"}) == [4]


def test_ジャンルで絞れる():
    # 画面は search_genre_id_list という名前で送ってくる（4=ハンズオン）
    assert ids({"search_genre_id_list": "4"}) == [2, 6]


def test_ジャンルを複数選べる():
    # 1=勉強会 と 4=ハンズオン の、どちらかに当てはまるもの
    assert ids({"search_genre_id_list": "1,4"}) == [1, 2, 5, 6]


def test_キーワード2つは両方を含むものだけ():
    # 「AI」と「初心者」の両方を含むのは、id 1 だけ
    assert ids({"keyword": "AI 初心者"}) == [1]


def test_大文字と小文字を区別しない():
    assert ids({"keyword": "ai"}) == [1, 6]


def test_全角スペースや余分なスペースでも区切れる():
    assert ids({"keyword": "AI　初心者"}) == [1]
    assert ids({"keyword": "  交流会  "}) == [4]


def test_キーワードとジャンルを組み合わせられる():
    assert ids({"keyword": "オンライン", "search_genre_id_list": "2"}) == [3, 7]


def test_当てはまらなければ0件():
    assert ids({"keyword": "あああ"}) == []


if __name__ == "__main__":
    tests = [(name, fn) for name, fn in list(globals().items()) if name.startswith("test_")]
    ok = 0
    for name, fn in tests:
        try:
            fn()
            print("○", name)
            ok += 1
        except Exception as e:  # 失敗したテストも、止めずに最後まで実行する
            print("×", name, "…", type(e).__name__, e)
    print()
    print(f"{ok} / {len(tests)} 通りました")
