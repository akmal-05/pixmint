"""Reading pages and contextual FAQs, assembled before the shared site chrome."""
from html import escape
from pathlib import Path


def rows(filename):
    return [line.split('|') for line in Path(filename).read_text(encoding='utf8').splitlines()]


lessons = rows('lessons.txt')
checks = rows('checks.txt')
assert len(checks) == len(pages) and len(lessons) == 10


def extra_answer(index):
    topic, question, answer = checks[index]
    slug, title = lessons[int(topic)][:2]
    return (f'<details><summary>{escape(question)}</summary><p>{escape(answer)}</p></details>'
            f'<p>Further reading · <a href="/{slug}/">{escape(title)}</a></p>')


def reading_pages():
    directory = []
    articles = {}
    for n, (slug, title, description, intro, first, body, last, finish) in enumerate(lessons):
        links = ''.join(f'<li><a href="/{pages[i][0]}/">{escape(pages[i][1])}</a></li>'
                        for i, check in enumerate(checks) if int(check[0]) == n)
        assert links
        articles[slug] = (escape(title), title + ' | Pixmint', description, escape(intro), [
            (escape(first), f'<p>{escape(body)}</p>'),
            (escape(last), f'<p>{escape(finish)}</p>'),
            ('Tools for this task', f'<ul>{links}</ul><a href="/guides/">All photo guides</a>')])
        directory.append((f'<a href="/{slug}/">{escape(title)}</a>', f'<p>{escape(description)}</p>'))
    articles['guides'] = ('Photo guides', 'Practical photo editing guides | Pixmint',
                          'Step-by-step advice for photo uploads, HEIC files, transparent logos, private sharing and more.',
                          'Choose a task to see worked examples and checks you can use on the finished file.', directory)
    return articles
