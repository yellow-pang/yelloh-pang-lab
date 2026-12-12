"""공개 GitHub Star 수집과 카탈로그 관리. Python 3.9+, 외부 패키지 없음."""
import argparse
import html
import json
import re
import subprocess
from datetime import datetime, timedelta, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
STARS = ROOT / 'data/stars.json'
CATEGORIES = ROOT / 'data/categories.json'


def fetch(owner):
    def api(*args):
        return subprocess.check_output(['gh', 'api', '--hostname', 'github.com', *args],
                                       encoding='utf-8', timeout=180)

    if api('user', '--jq', '.login').strip() != owner:
        raise ValueError('GitHub 계정이 data/stars.json의 owner와 다릅니다.')
    return json.loads(api('user/starred?per_page=100&sort=created&direction=desc',
                          '-H', 'Accept: application/vnd.github.star+json',
                          '--paginate', '--slurp'))


def merge(previous, pages, allowed_missing=()):
    """소유자나 이름이 바뀌어도 같은 ID의 수동 편집 필드는 유지한다."""
    old = {row['id']: row for row in previous}
    result = []
    seen = set()
    for page in pages:
        for event in page:
            repo = event['repo']
            if repo['private'] is not False or repo['visibility'] != 'public':
                continue
            key = repo['id']
            if key in seen:
                raise ValueError('중복 ID: 수집 중 목록이 바뀌었는지 확인하세요.')
            seen.add(key)
            fields = {k: old[key][k] for k in ('category', 'summary', 'tags', 'note')} if key in old else {
                'category': 'review', 'summary': '공식 README에서 용도 확인 필요.',
                'tags': [], 'note': '',
            }
            result.append(dict(id=key, name=repo['full_name'], starred_at=event['starred_at'],
                               language=repo['language'], archived=repo['archived'],
                               description=repo['description'], **fields))
    if not result:
        raise ValueError('공개 Star 응답이 비어 있어 갱신하지 않습니다.')
    missing = old.keys() - seen
    if missing != set(allowed_missing):
        raise ValueError(f'목록에서 빠진 ID: {sorted(missing)}. 다시 조회한 뒤 --allow-missing으로 확인하세요.')
    if any(old[key]['note'] for key in missing):
        raise ValueError('빠진 항목의 메모를 별도 보관하고 note를 비운 뒤 다시 실행하세요.')
    return result


def local_date(value):
    utc = datetime.strptime(value, '%Y-%m-%dT%H:%M:%SZ').replace(tzinfo=timezone.utc)
    return utc.astimezone(timezone(timedelta(hours=9))).date().isoformat()


def validate(rows, categories, strict=False):
    if 'review' not in categories or any(not re.fullmatch('[a-z][a-z0-9-]*', key)
                                          or not label.strip() for key, label in categories.items()):
        raise ValueError('카테고리 키와 이름을 확인하세요.')
    if not rows or len({r['id'] for r in rows}) != len(rows):
        raise ValueError('빈 목록 또는 중복 ID입니다.')
    if len({r['name'].casefold() for r in rows}) != len(rows):
        raise ValueError('저장소 이름이 중복됩니다.')
    fields = {'id', 'name', 'starred_at', 'language', 'archived', 'description',
              'category', 'summary', 'tags', 'note'}
    for row in rows:
        name, key, tags = row['name'], row['category'], row['tags']
        if (set(row) != fields or type(row['id']) is not int or row['id'] <= 0
                or not re.fullmatch(r'[\w.-]+/[\w.-]+', name, re.ASCII)
                or not isinstance(row['archived'], bool) or not isinstance(row['note'], str)
                or key not in categories or not re.search('[가-힣]', row['summary'])):
            raise ValueError(f'{name}: 필드, 요약 또는 분류 오류')
        if (not isinstance(tags, list) or any(not tag.strip() for tag in tags)
                or len({tag.strip().casefold() for tag in tags}) != len(tags)
                or (key != 'review' and not 3 <= len(tags) <= 7)):
            raise ValueError(f'{name}: 태그를 확인하세요.')
        if strict and key == 'review':
            raise ValueError(f'{name}: 분류 검토가 남아 있습니다.')
        local_date(row['starred_at'])
    times = [r['starred_at'] for r in rows]
    if times != sorted(times, reverse=True):
        raise ValueError('최근 Star 순서가 아닙니다.')


def cell(value):
    text = html.escape(' '.join(value.split()), quote=False)
    return re.sub(r'([\\|\[\]`*])', r'\\\1', text)


def table(rows, categories, prefix=None):
    header = ['저장소', '무엇을 할 수 있나?', '검색어', 'Star 날짜']
    if prefix is not None:
        header.insert(1, '분류')
    lines = [header, ['---'] * len(header)]
    for row in rows:
        name = row['name']
        link = f'[{name}](https://github.com/{name})'
        if row['archived']:
            link += ' (보관됨)'
        summary = cell(row['summary'])
        if row['note']:
            summary += '<br>메모: ' + cell(row['note'])
        tags = list(row['tags'])
        if row['language'] and row['language'].casefold() not in {t.casefold() for t in tags}:
            tags.append(row['language'])
        fields = [link, summary, cell(' · '.join(tags)), local_date(row['starred_at'])]
        if prefix is not None:
            key = row['category']
            fields.insert(1, f'[{categories[key]}]({prefix}categories/{key}.md)')
        lines.append(fields)
    return '\n'.join('| ' + ' | '.join(line) + ' |' for line in lines)


def render(rows, categories):
    pages = {}
    index = ['| 용도별로 찾기 | 개수 |', '| --- | ---: |']
    for key, title in categories.items():
        group = [row for row in rows if row['category'] == key]
        if not group:
            continue
        path = f'stars/categories/{key}.md'
        index.append(f'| [{title}]({path}) | {len(group)} |')
        group.sort(key=lambda r: r['name'].split('/')[1].casefold())
        pages[path] = (f'# {title}\n\n[처음으로](../../README.md) · [전체 목록](../all.md)'
                       f' · [최근 추가](../recent.md)\n\n{len(group)}개 · 프로젝트 이름순 · 날짜는 한국 시간 기준\n\n'
                       + table(group, categories) + '\n')
    for filename, title, selected in [('all', '전체 Star', rows), ('recent', '최근 추가', rows[:30])]:
        pages[f'stars/{filename}.md'] = (
            f'# {title}\n\n[처음으로](../README.md) · [전체 목록](all.md) · [최근 추가](recent.md)\n\n'
            f'{len(selected)}개 · 최근 Star 순 · 날짜는 한국 시간 기준\n\n'
            + table(selected, categories, '') + '\n')
    pages['README.md'] = (
        '# Yelloh, Pang!\n\n'
        'GitHub에서 Star한 공개 프로젝트를 용도별로 모았습니다. '
        '이름이 기억나지 않으면 전체 목록에서 `음성 합성`, `코드 리뷰`, `로그`처럼 하고 싶은 일을 검색하세요.\n\n'
        f'**[전체 {len(rows)}개](stars/all.md)** · [최근 {min(len(rows), 30)}개](stars/recent.md)'
        ' · [분류 기준](docs/classification-rules.md) · [갱신 방법](docs/maintenance.md)\n\n'
        + '\n'.join(index) + '\n\n## 최근 Star\n\n'
        + table(rows[:5], categories, 'stars/') + '\n\n'
        '날짜는 한국 시간 기준입니다. `보관됨`은 GitHub에서 보관 처리된 저장소입니다.\n')
    return {path: MARKER + text for path, text in pages.items()}


MARKER = '<!-- catalog.py 생성 문서: data/stars.json에서 수정하세요. -->\n\n'


def publish(root, pages, check=False):
    targets = {root / name: text for name, text in pages.items()}
    stale = [p for p in (root / 'stars/categories').glob('*.md')
             if p not in targets and p.read_text(encoding='utf-8').startswith(MARKER)]
    changed = [p for p, text in targets.items()
               if not p.exists() or p.read_text(encoding='utf-8') != text]
    if check:
        if changed or stale:
            raise ValueError('다시 생성할 파일: ' + ', '.join(p.name for p in changed + stale))
        return
    for path in changed:
        if path.exists() and not path.read_text(encoding='utf-8').startswith(MARKER):
            raise ValueError(f'직접 작성한 파일이므로 덮어쓰지 않습니다: {path}')
    for path in changed:
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(targets[path], encoding='utf-8')
    for path in stale:
        path.unlink()


def report(old, new):
    before = {r['id']: r for r in old}
    for row in new:
        previous = before.get(row['id'])
        if not previous:
            print('신규:', row['name'])
        elif previous != row:
            changed = ', '.join(k for k in row if row[k] != previous[k])
            print(f"변경: {previous['name']} → {row['name']} ({changed})")
    print(f'공개 Star {len(old)} → {len(new)}개')


def find(rows, words, category=None):
    matches = []
    for row in rows:
        if category and row['category'] != category:
            continue
        text = ' '.join([row['name'], row['summary'], *row['tags'],
                         row['language'] or '', row['note']]).casefold()
        if all(word.casefold() in text for word in words):
            matches.append(row)
    return matches


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest='action', required=True)
    sync = commands.add_parser('sync', help='GitHub 변경 미리보기 (기본은 읽기 전용)')
    sync.add_argument('--apply', action='store_true', help='원본 JSON에 반영')
    sync.add_argument('--allow-missing', type=int, nargs='+', default=[], metavar='ID')
    commands.add_parser('build', help='원본 JSON으로 Markdown 생성')
    check = commands.add_parser('check', help='데이터와 생성 문서 검증')
    check.add_argument('--strict', action='store_true', help='미분류도 오류로 처리')
    check.add_argument('--live', action='store_true', help='GitHub 최신 공개 목록과도 비교')
    search = commands.add_parser('find', help='용도, 이름, 태그, 언어, 메모에서 검색')
    search.add_argument('--category', help='지정한 분류 키에서만 검색')
    search.add_argument('words', nargs='*')
    args = parser.parse_args()
    original = STARS.read_text(encoding='utf-8')
    source = json.loads(original)
    rows = source['stars']
    categories = json.loads(CATEGORIES.read_text(encoding='utf-8'))
    validate(rows, categories, getattr(args, 'strict', False))
    if args.action == 'find':
        if not args.category and not args.words:
            parser.error('검색어나 --category를 입력하세요.')
        if args.category and args.category not in categories:
            parser.error('사용 가능한 분류: ' + ', '.join(categories))
        matches = find(rows, args.words, args.category)
        for row in matches:
            print(f"https://github.com/{row['name']}  {row['summary']}")
        if not matches:
            print('일치하는 항목이 없습니다.')
        return
    if args.action == 'sync' or getattr(args, 'live', False):
        new = merge(rows, fetch(source['owner']), getattr(args, 'allow_missing', []))
        validate(new, categories)
        report(rows, new)
        if args.action == 'sync':
            if args.apply and new != rows:
                if STARS.read_text(encoding='utf-8') != original:
                    raise ValueError('조회 중 원본이 변경되었습니다. 다시 실행하세요.')
                source['stars'] = new
                STARS.write_text(json.dumps(source, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
                print('원본 반영 완료. 분류를 검토한 뒤 build를 실행하세요.')
            return
        if rows != new:
            raise ValueError('GitHub 공개 목록과 다릅니다. sync로 확인하세요.')
    pages = render(rows, categories)
    publish(ROOT, pages, check=args.action == 'check')
    remaining = sum(r['category'] == 'review' for r in rows)
    print(f"{args.action}: 공개 {len(rows)}개 · 분류 검토 {remaining}개 · 문서 {len(pages)}개")


if __name__ == '__main__':
    try:
        main()
    except (OSError, subprocess.SubprocessError, ValueError, KeyError, TypeError) as exc:
        raise SystemExit(f'중단: {exc}') from exc
