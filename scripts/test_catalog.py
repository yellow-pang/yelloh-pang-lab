"""저장소를 수정하거나 GitHub에 접속하지 않는 카탈로그 회귀 테스트."""
import tempfile
import unittest
from pathlib import Path

import catalog


def star(repo_id=7, name='sample/new', private=False):
    return {'starred_at': '2025-01-02T18:00:00Z', 'repo': {
        'id': repo_id, 'full_name': name, 'private': private,
        'visibility': 'private' if private else 'public',
        'language': 'Go', 'archived': False, 'description': 'sample',
    }}


class CatalogTest(unittest.TestCase):
    def test_home_links_to_handwritten_experiment_guides(self):
        rows = catalog.merge([], [[star()]])
        pages = catalog.render(rows, {'review': '분류 검토'})
        for path in ('docs/star-experiments.md', 'docs/mac-labs/README.md', 'docs/mac-labs/projects.md'):
            with self.subTest(path=path):
                self.assertIn(f']({path})', pages['README.md'])
                self.assertNotIn(path, pages)

    def test_personal_marks_are_optional_and_independent_of_notes(self):
        rows = catalog.merge([], [[star()]])
        cats = {'review': '분류 검토'}
        for flags, label in [({}, ''), ({'tried': True}, '직접 써 봄'),
                             ({'recommended': True}, '추천'),
                             ({'tried': True, 'recommended': True}, '직접 써 봄 · 추천'),
                             ({'tried': False, 'recommended': False}, '')]:
            for note in ('', '기록'):
                with self.subTest(flags=flags, note=note):
                    row = dict(rows[0], note=note, **flags)
                    catalog.validate([row], cats)
                    pages = catalog.render([row], cats)
                    self.assertEqual('stars/thoughts.md' in pages, bool(note))
                    for text in pages.values():
                        link = '[sample/new](https://github.com/sample/new)'
                        self.assertIn(link + ('<br>' + label if label else '') + ' |', text)

    def test_personal_marks_reject_non_boolean_values_and_unknown_keys(self):
        row = catalog.merge([], [[star()]])[0]
        for flags in ({'tried': 1}, {'recommended': 'false'}, {'tried': None}, {'recommend': True}):
            with self.subTest(flags=flags), self.assertRaises(ValueError):
                catalog.validate([dict(row, **flags)], {'review': '분류 검토'})

    def test_thoughts_only_show_authored_text_in_star_order(self):
        rows = catalog.merge([], [[star(), star(8, 'sample/empty'), star(9, 'sample/abc')]])
        cats = {'review': '분류 검토'}
        rows[1]['note'] = ' \t\n '
        pages = catalog.render(rows, cats)
        self.assertNotIn('stars/thoughts.md', pages)
        self.assertIn('추천', pages['README.md'])
        for text in pages.values():
            self.assertNotIn('thoughts.md', text)
            self.assertNotIn('내 생각', text)
            self.assertNotIn('메모:', text)

        rows[0]['note'] = 'a | b\n<테스트>'
        rows[2]['note'] = '두 번째 기록'
        pages = catalog.render(rows, cats)
        thoughts = pages['stars/thoughts.md']
        self.assertNotIn('sample/empty', thoughts)
        self.assertLess(thoughts.index('sample/new'), thoughts.index('sample/abc'))
        self.assertIn('최근 Star 순', thoughts)
        self.assertIn('(stars/thoughts.md)', pages['README.md'])
        self.assertIn('(../thoughts.md)', pages['stars/categories/review.md'])
        self.assertIn('(thoughts.md)', pages['stars/all.md'])
        for text in pages.values():
            self.assertEqual(text.count('<br>**내 생각:**'), 2)
            self.assertIn(r'a \| b &lt;테스트&gt;', text)
        self.assertEqual(rows[0]['note'], 'a | b\n<테스트>')

    def test_category_shows_search_key_and_ignores_unrelated_star_counts(self):
        cats = {'review': '분류 검토', 'media': '미디어'}
        rows = catalog.merge([], [[star(), star(8, 'sample/other')]])
        rows[0].update(category='media', tags=['영상', '음성', '음악'])
        path = 'stars/categories/media.md'
        page = catalog.render(rows, cats)[path]
        self.assertIn('--category media', page)
        self.assertIn('../../README.md#용도별로-찾기', page)
        self.assertEqual(catalog.render(rows[:1], cats)[path], page)

    def test_find_does_not_match_unrelated_category_words(self):
        rows = catalog.merge([], [[star(), star(8, 'sample/logs')]])
        rows[0].update(category='monitoring', summary='서버 측정값을 수집한다.')
        rows[1].update(category='monitoring', summary='로그를 수집한다.', tags=['LogQL'])
        self.assertEqual(catalog.find(rows, ['로그', '수집'], 'monitoring'), rows[1:])
        self.assertEqual(catalog.find(rows, ['logql']), rows[1:])
        self.assertEqual(catalog.find(rows, ['로그'], 'devtools'), [])

    def test_find_personal_marks_combines_only_explicit_choices(self):
        rows = catalog.merge([], [[star(), star(8, 'sample/other'), star(9, 'sample/both'),
                                   star(10, 'sample/note')]])
        rows[0].update(tried=True, recommended=False)
        rows[1].update(recommended=True)
        rows[2].update(tried=True, recommended=True, category='media', note='기록')
        rows[3].update(note='직접 써 봄 · 추천')
        self.assertEqual(catalog.find(rows, [], tried=True), [rows[0], rows[2]])
        self.assertEqual(catalog.find(rows, [], recommended=True), rows[1:3])
        self.assertEqual(catalog.find(rows, [], tried=True, recommended=True), [rows[2]])
        self.assertEqual(catalog.find(rows, ['기록'], 'media', thoughts=True, tried=True), [rows[2]])
        self.assertEqual(catalog.find(rows, [], 'review', thoughts=True, recommended=True), [])

    def test_find_thoughts_combines_with_words_and_category(self):
        rows = catalog.merge([], [[star(), star(8, 'sample/empty'), star(9, 'sample/other')]])
        rows[0].update(category='media', note='첫 줄\n두 번째 줄')
        rows[1].update(category='media', note=' \t ')
        rows[2]['note'] = '두 번째 줄'
        self.assertEqual(catalog.find(rows, ['두', '번째']), rows[::2])
        self.assertEqual(catalog.find(rows, [], thoughts=True), rows[::2])
        self.assertEqual(catalog.find(rows, ['번째', 'go'], 'media', thoughts=True), rows[:1])
        self.assertEqual(catalog.find(rows, ['첫'], 'review', thoughts=True), [])
        self.assertEqual(catalog.find(rows, [], 'media'), rows[:2])

    def test_transfer_preserves_editorial_data_and_filters_private(self):
        previous = dict(id=7, name='sample/old', category='devtools',
                        summary='개발 도구다.', tags=['Go', '개발', '테스트'], note='다시 볼 것')
        pages = [[star(8, 'sample/hidden', True)], [star()]]
        rows = catalog.merge([previous], pages)
        self.assertEqual([row['name'] for row in rows], ['sample/new'])
        for key in ('summary', 'category', 'tags', 'note'):
            self.assertEqual(rows[0][key], previous[key])
        self.assertEqual(catalog.merge(rows, pages), rows)

    def test_sync_protects_personal_marks_by_id_without_inferring_new_ones(self):
        old = catalog.merge([], [[star()]])
        old[0].update(tried=True, recommended=False)
        pages = [[star(7, 'other/renamed'), star(8, 'sample/new')]]
        rows = catalog.merge(old, pages)
        self.assertEqual(rows[0], dict(old[0], name='other/renamed'))
        self.assertNotIn('tried', rows[1])
        self.assertNotIn('recommended', rows[1])
        self.assertEqual(catalog.merge(rows, pages), rows)

    def test_missing_marked_project_cannot_be_removed_even_without_note(self):
        for mark in ('tried', 'recommended'):
            rows = catalog.merge([], [[star(), star(8, 'sample/other')]])
            rows[1][mark] = True
            with self.subTest(mark=mark), self.assertRaises(ValueError):
                catalog.merge(rows, [[star()]], [8])

    def test_missing_ids_are_explicit_and_notes_never_lost(self):
        old = catalog.merge([], [[star(), star(8, 'sample/other')]])
        with self.assertRaises(ValueError):
            catalog.merge(old, [[star()]])
        with self.assertRaises(ValueError):
            catalog.merge(old, [[star()]], [7])
        self.assertEqual(len(catalog.merge(old, [[star()]], [8])), 1)
        old[1]['note'] = '보존'
        with self.assertRaises(ValueError):
            catalog.merge(old, [[star()]], [8])
        with self.assertRaises(ValueError):
            catalog.merge(old, [[star()], [star()]])

    def test_new_stars_are_visible_until_reviewed(self):
        rows = catalog.merge([], [[star()]])
        categories = {'review': '분류 검토', 'devtools': '개발 도구'}
        catalog.validate(rows, categories)
        with self.assertRaises(ValueError):
            catalog.validate(rows, categories, strict=True)
        rows[0].update(category='devtools', summary='문서와 표를 정리하는 도구다.',
                       tags=['문서', '표', 'Markdown'], note='a | b\n예시')
        catalog.validate(rows, categories, strict=True)
        views = catalog.render(rows, categories)
        for page in ('stars/all.md', 'stars/recent.md', 'stars/categories/devtools.md'):
            self.assertIn('[sample/new](https://github.com/sample/new)', views[page])
            self.assertIn('2025-01-03', views[page])
            self.assertNotIn('a | b', views[page])
        self.assertIn('stars/categories/devtools.md', views['README.md'])
        self.assertNotIn('stars/categories/review.md', views['README.md'])
        self.assertEqual(views, catalog.render(rows, categories))

    def test_last_note_removal_retires_only_generated_thoughts(self):
        rows = catalog.merge([], [[star()]])
        cats = {'review': '분류 검토'}
        empty = catalog.render(rows, cats)
        rows[0]['note'] = '기록'
        written = catalog.render(rows, cats)
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            path = root / 'stars/thoughts.md'
            catalog.publish(root, written)
            self.assertIn('기록', path.read_text(encoding='utf-8'))
            with self.assertRaisesRegex(ValueError, 'thoughts.md'):
                catalog.publish(root, empty, check=True)
            self.assertTrue(path.exists())
            catalog.publish(root, empty)
            self.assertFalse(path.exists())
            path.write_text('직접 쓴 문서', encoding='utf-8')
            catalog.publish(root, empty)
            with self.assertRaisesRegex(ValueError, '직접 작성'):
                catalog.publish(root, written)
            self.assertEqual(path.read_text(encoding='utf-8'), '직접 쓴 문서')
            catalog.publish(root, empty, check=True)

    def test_build_retires_only_obsolete_generated_pages(self):
        rows = catalog.merge([], [[star()]])
        cats = {'review': '분류 검토', 'media': '미디어'}
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            pages = catalog.render(rows, cats)
            catalog.publish(root, pages)
            catalog.publish(root, pages, check=True)
            folder = root / 'stars/categories'
            (folder / 'custom.md').write_text('개인 문서', encoding='utf-8')
            rows[0].update(category='media', tags=['영상', '음성', '음악'])
            pages = catalog.render(rows, cats)
            with self.assertRaises(ValueError):
                catalog.publish(root, pages, check=True)
            self.assertTrue((folder / 'review.md').exists())
            catalog.publish(root, pages)
            self.assertFalse((folder / 'review.md').exists())
            self.assertTrue((folder / 'custom.md').is_file())
            self.assertTrue((folder / 'media.md').is_file())
