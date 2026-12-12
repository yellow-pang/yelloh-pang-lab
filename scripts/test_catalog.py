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
    def test_find_does_not_match_unrelated_category_words(self):
        rows = catalog.merge([], [[star(), star(8, 'sample/logs')]])
        rows[0].update(category='monitoring', summary='서버 측정값을 수집한다.')
        rows[1].update(category='monitoring', summary='로그를 수집한다.', tags=['LogQL'])
        self.assertEqual(catalog.find(rows, ['로그', '수집'], 'monitoring'), rows[1:])
        self.assertEqual(catalog.find(rows, ['logql']), rows[1:])
        self.assertEqual(catalog.find(rows, ['로그'], 'devtools'), [])

    def test_transfer_preserves_editorial_data_and_filters_private(self):
        previous = dict(id=7, name='sample/old', category='devtools',
                        summary='개발 도구다.', tags=['Go', '개발', '테스트'], note='다시 볼 것')
        pages = [[star(8, 'sample/hidden', True)], [star()]]
        rows = catalog.merge([previous], pages)
        self.assertEqual([row['name'] for row in rows], ['sample/new'])
        for key in ('summary', 'category', 'tags', 'note'):
            self.assertEqual(rows[0][key], previous[key])
        self.assertEqual(catalog.merge(rows, pages), rows)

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
