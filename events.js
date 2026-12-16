// イベント一覧の動き：URLの「?」以降（検索条件）を読み、一致するイベントだけを表示します。
// 例）events.html?keyword=AI&search_genre_id_list=1

const params = new URLSearchParams(location.search);

// キーワード：URLの keyword を読む
const keyword = params.get("keyword") || "";

// ジャンル：選んだジャンルの番号を読む
const genre = params.get("search_genre_id_list");

// 入力欄に、今の検索条件を入れ直す
document.getElementById("keyword").value = keyword;
document.getElementById("genre").value = genre || "";

// 絞り込み
const words = keyword.trim().split(/\s+/).filter(Boolean);
const result = EVENTS.filter((e) => {
  const text = (e.title + " " + e.desc + " " + e.place).toLowerCase();
  const okKeyword = words.every((w) => text.includes(w.toLowerCase()));
  const okGenre = !genre || e.genre === Number(genre);
  return okKeyword && okGenre;
});

// 表示
document.getElementById("result-count").textContent = result.length + "件のイベント";
document.getElementById("event-list").innerHTML = result
  .map(
    (e) => `
    <article class="card">
      <span class="tag">${GENRES[e.genre]}</span>
      <h3>${e.title}</h3>
      <p class="meta">${e.date} ／ ${e.place}</p>
      <p class="desc">${e.desc}</p>
    </article>`
  )
  .join("");
document.getElementById("empty").hidden = result.length > 0;
