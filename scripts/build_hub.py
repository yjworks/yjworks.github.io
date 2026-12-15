#!/usr/bin/env python3
"""dibrain.dev(Cloudflare Pages 프로젝트 dibrain-hub)의 첫 화면과 옛 블로그 주소 이전을 만든다.

블로그는 blog.dibrain.dev 로 옮겼다. dibrain.dev 는 앱·도구 첫 화면이 되고,
예전 블로그 주소(dibrain.dev/2026/09/…)로 들어온 사람은 같은 경로의 새 주소로 보낸다.

  python3 scripts/build_hub.py <블로그 빌드 폴더> <출력 폴더>

- hub/ 의 첫 화면을 그대로 복사한다.
- 블로그 빌드의 모든 index.html 경로마다 새 주소로 보내는 작은 페이지를 만든다
  (canonical + meta refresh 0초 + JS). 실제 이전은 _redirects 의 301 이 하고, 이 페이지는 대비책이다.
- RSS 는 구독기가 meta refresh 를 따르지 않으므로 블로그 피드를 그대로 복사한다.
- 이미 공유된 링크의 미리보기가 깨지지 않게 글 이미지와 기본 파일도 복사한다.
- 모든 기능은 /tools/<slug>/ (yjworks/tools 저장소)에 있다. 2026-12-15 에 딴짓 게임·클립박스·스냅박스를 tools 로 옮겼고,
  옛 주소(/games/…, /clip-box/, /snap-box/)는 _redirects 의 301 로 새 주소에 보낸다.
  키즈랩·AI 샷·천하삼분·꿈마을은 dibrain.dev 에서 뺐다(운영자가 다른 곳에서 연다).
"""
import html, pathlib, shutil, sys

NEW = "https://blog.dibrain.dev"
blog, out = pathlib.Path(sys.argv[1]), pathlib.Path(sys.argv[2])
hub = pathlib.Path(__file__).resolve().parent.parent / "hub"
if out.exists():
    shutil.rmtree(out)
shutil.copytree(hub, out)

# 도구 목록을 HTML 에 직접 넣는다. 페이지가 뜬 뒤 불러오는 방식만으로는 캐시·네트워크 문제로
# 빈 칸이 될 수 있고, 검색엔진도 도구 링크를 보지 못한다. 불러오지 못하면 비워 두고 JS 가 채운다.
# 분류 순서와 주소 조각(#t-life 등)은 hub/index.html 스크립트의 GROUPS 와 같게 둔다.
import json, os, urllib.request
GROUPS = [("생활 계산", "life"), ("게임", "game"), ("문서·텍스트", "docs"), ("PDF", "pdf"), ("사진 편집", "photo"), ("이미지 변환", "image"),
          ("오디오·영상", "media"), ("공부·집중", "focus"), ("모임·놀이", "play"), ("3D 프린팅", "3d")]


def tool_sections(tools):
    """분류별 묶음 HTML 과 첫 화면 바로가기 칩 HTML 을 만든다. 목록에 없는 분류는 뒤에 붙인다."""
    order, ids, by = [g for g, _ in GROUPS], dict(GROUPS), {}
    for t in tools:
        g = t.get("group") or "기타"
        if g not in by:
            by[g] = []
            if g not in order:
                order.append(g)
        by[g].append(t)
    groups = [(g, "t-" + ids.get(g, f"g{i}"), by[g]) for i, g in enumerate(order) if g in by]
    e = html.escape
    body = "".join(
        f'<div class="group" id="{gid}"><h3>{e(g)} <small>{len(ts)}</small></h3><div class="grid">'
        + "".join(
            f'<a class="card" href="/tools/{e(t["slug"])}/">'
            f'<img src="{e(t.get("icon") or "/tools/" + t["slug"] + "/icon.svg")}" alt="" loading="lazy">'
            f'<div><p class="t">{e(t["name"])}</p><p class="d">{e(t.get("desc", ""))}</p></div></a>'
            for t in ts)
        + "</div></div>"
        for g, gid, ts in groups)
    chips = "".join(f'<li><a class="chip" href="#{gid}">{e(g)} <b>{len(ts)}</b></a></li>' for g, gid, ts in groups)
    return body, chips


def signature(tools):
    """목록이 달라졌는지 보는 값. hub/index.html 스크립트의 sig() 와 같은 규칙: 이름·분류·종류가 바뀌면 다시 그린다."""
    return " ".join(f'{t["slug"]}|{t.get("group", "")}|{t.get("kind", "tool")}|{t.get("name", "")}' for t in tools)


parts = {"<!--TOOLS-->": "", "<!--TOOL_CHIPS-->": "", "<!--TOOLS_SLUGS-->": "",
         "<!--TOOLS_NOTE-->": "파일은 서버로 보내지 않고 브라우저 안에서만 처리합니다."}
try:
    local = os.environ.get("HUB_TOOLS_REGISTRY")   # 로컬 시험용: tools 저장소의 dist/registry.json 경로
    if local:
        tools = json.loads(pathlib.Path(local).read_text(encoding="utf-8"))
    else:
        with urllib.request.urlopen("https://dibrain.dev/tools/registry.json", timeout=15) as r:
            tools = json.load(r)
    body, chips = tool_sections(tools)
    parts.update({
        "<!--TOOLS-->": body, "<!--TOOL_CHIPS-->": chips,
        "<!--TOOLS_SLUGS-->": html.escape(signature(tools)),
    })
    print(f"hub: {len(tools)} pages baked in")
except Exception as e:
    print(f"hub: tool registry not available ({e}); JS will fill it")
idx = out / "index.html"
page = idx.read_text(encoding="utf-8")
for k, v in parts.items():
    page = page.replace(k, v)
idx.write_text(page, encoding="utf-8")

STUB = """<!doctype html>
<html lang="ko"><head><meta charset="utf-8">
<title>블로그 주소가 바뀌었습니다</title>
<link rel="canonical" href="{url}">
<meta http-equiv="refresh" content="0; url={url}">
<meta name="viewport" content="width=device-width, initial-scale=1">
<script>location.replace({js} + location.search + location.hash);</script>
</head><body style="font-family:sans-serif;padding:24px">
<p>블로그가 <a href="{url}">{url}</a> 로 옮겼습니다. 자동으로 이동하지 않으면 링크를 눌러 주세요.</p>
</body></html>
"""

n, redirects = 0, []
for page in sorted(blog.rglob("index.html")):
    rel = page.parent.relative_to(blog).as_posix()
    if rel == ".":
        continue                                   # 루트는 첫 화면
    url = f"{NEW}/{rel}/"
    dst = out / rel / "index.html"
    dst.parent.mkdir(parents=True, exist_ok=True)
    dst.write_text(STUB.format(url=html.escape(url), js=repr(url)), encoding="utf-8")
    redirects += [f"/{rel}/ {url} 301", f"/{rel} {url} 301"]
    n += 1

# Cloudflare Pages 는 _redirects 로 진짜 301 을 보낸다(검색엔진이 순위를 새 주소로 넘긴다).
# 위의 안내 페이지는 _redirects 를 읽지 않는 호스팅에서만 쓰이는 대비책이다.
# 목록에 없는 옛 블로그 경로(나중에 지운 글 등)는 앞부분이 같으면 블로그의 같은 경로로 보낸다.
OLD_PREFIXES = ["2025", "2026", "2027", "en", "tags", "categories", "posts", "guides", "archives", "search", "about", "privacy", "page"]
redirects += [f"/{p}/* {NEW}/{p}/:splat 301" for p in OLD_PREFIXES]

# 2026-12-15: 딴짓 게임·클립박스·스냅박스를 /tools/ 로 옮겼다. 페이지 주소만 정확히 옮기고(splat 을 쓰지 않는다),
# sw.js 는 옮기지 않는다 — 서비스 워커 스크립트가 리다이렉트되면 브라우저가 갱신을 거부해 옛 캐시가 남는다.
MOVED = {"/clip-box/": "/tools/clip-box/", "/snap-box/": "/tools/snap-box/", "/games/": "/#t-game"}
for g in ["2048", "breakout", "janggi", "kkodle", "minesweeper", "nonogram", "omok", "reversi",
          "solitaire", "sudoku", "yut"]:
    MOVED[f"/games/games/{g}/"] = f"/tools/{g}/"
# 테트리스는 상표 문제로 '블록 쌓기'(/tools/block-stack/)로 이름과 주소를 바꿨다(2026-12-15).
MOVED["/games/games/tetris/"] = "/tools/block-stack/"
MOVED["/tools/tetris/"] = "/tools/block-stack/"
for old, new in MOVED.items():
    redirects += [f"{old} {new} 301", f"{old}index.html {new} 301", f"{old.rstrip('/')} {new} 301"]
(out / "_redirects").write_text("\n".join(redirects) + "\n", encoding="utf-8")

# 피드: 구독기가 계속 새 글을 받도록 블로그 피드를 그대로 둔다(링크는 이미 blog.dibrain.dev).
for feed in ["index.xml", "en/index.xml"]:
    if (blog / feed).exists():
        (out / feed).parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(blog / feed, out / feed)

# 공유된 링크 미리보기용 이미지와 기본 파일
if (blog / "images").exists():
    shutil.copytree(blog / "images", out / "images", dirs_exist_ok=True)
# 파비콘은 첫 화면 것(hub/, 파랑 마크)을 쓴다. 블로그는 짙은 바탕 마크라 여기서 가져오지 않는다.
for f in ["og-default.png", "ads.txt"]:
    if (blog / f).exists():
        shutil.copy2(blog / f, out / f)

(out / "robots.txt").write_text(
    "User-agent: *\nAllow: /\n\nUser-agent: Yeti\nAllow: /\n\n"
    "Sitemap: https://dibrain.dev/sitemap.xml\nSitemap: https://dibrain.dev/tools/sitemap.xml\n"
    "Sitemap: https://blog.dibrain.dev/sitemap.xml\n",
    encoding="utf-8")
# 첫 화면만. 계산기·게임 등 모든 페이지는 /tools/sitemap.xml, 블로그는 blog.dibrain.dev/sitemap.xml 이 따로 있다.
HUB_URLS = ["/"]

# 옛 딴짓(/games/)은 사이트 전체를 맡는 서비스 워커를 깔았다. 그 자리에 스스로 지우는 워커를 둬서,
# 설치·방문했던 기기가 다음에 갱신을 확인할 때 옛 캐시를 지우고 물러나게 한다.
KILL_SW = """/* 딴짓은 dibrain.dev/tools/ 로 옮겼다(2026-12-15). 옛 서비스 워커와 캐시를 지우고 물러난다. */
self.addEventListener('install', () => self.skipWaiting());
self.addEventListener('activate', (e) => {
  e.waitUntil(caches.keys().then((ks) => Promise.all(ks.filter((k) => k.startsWith('games-')).map((k) => caches.delete(k))))
    .then(() => self.registration.unregister())
    .then(() => self.clients.matchAll({ type: 'window' }))
    .then((cs) => cs.forEach((c) => c.navigate(c.url))));
});
"""
(out / "games").mkdir(parents=True, exist_ok=True)
(out / "games" / "sw.js").write_text(KILL_SW, encoding="utf-8")
(out / "sitemap.xml").write_text(
    '<?xml version="1.0" encoding="UTF-8"?>\n'
    '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
    + "".join(f"  <url><loc>https://dibrain.dev{u}</loc></url>\n" for u in HUB_URLS)
    + "</urlset>\n", encoding="utf-8")

# 404: 예전 블로그 경로처럼 보이면 블로그로, 아니면 첫 화면 안내
(out / "404.html").write_text("""<!doctype html>
<html lang="ko"><head><meta charset="utf-8"><title>페이지를 찾을 수 없습니다</title>
<meta name="viewport" content="width=device-width, initial-scale=1">
<script>
  var p = location.pathname;
  if (/^\\/(20\\d\\d|en|tags|categories|posts|guides|archives|search|about|privacy)(\\/|$)/.test(p))
    location.replace('""" + NEW + """' + p + location.search + location.hash);
</script></head>
<body style="font-family:sans-serif;padding:24px">
<p>페이지를 찾을 수 없습니다. <a href="/">DigitalBrain 첫 화면</a> · <a href='""" + NEW + """/'>블로그</a></p>
</body></html>
""", encoding="utf-8")

print(f"hub: {n} redirect pages, {len(redirects)} _redirects rules -> {out}")
