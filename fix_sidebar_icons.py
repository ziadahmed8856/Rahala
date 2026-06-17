from pathlib import Path

root = Path('.')
html_files = list(root.rglob('*.html'))
css_files = list(root.rglob('*.css'))

link_replacements = {
    '>Login</a>': '><i class="fas fa-user"></i> Login</a>',
    '>Europe</a>': '><i class="fas fa-globe"></i> Europe</a>',
    '>Middle East</a>': '><i class="fas fa-map-marker-alt"></i> Middle East</a>',
    '>Southeast Asia</a>': '><i class="fas fa-map"></i> Southeast Asia</a>',
    '>Latin America</a>': '><i class="fas fa-flag"></i> Latin America</a>',
}

updated_html = []
for html_file in html_files:
    text = html_file.read_text(encoding='utf-8')
    if 'class="sidebar"' not in text:
        continue
    original = text
    for old, new in link_replacements.items():
        text = text.replace(old, new)
    if text != original:
        html_file.write_text(text, encoding='utf-8')
        updated_html.append(str(html_file))

updated_css = []
for css_file in css_files:
    text = css_file.read_text(encoding='utf-8')
    if '.sidebar a {' not in text:
        continue
    if 'display: flex;' in text and '.sidebar a i {' in text:
        continue
    updated = False
    if '.sidebar a {' in text and 'display: flex;' not in text:
        text = text.replace('.sidebar a {', '.sidebar a {\n    display: flex;\n    align-items: center;\n    gap: 10px;')
        updated = True
    if '.sidebar a i {' not in text:
        if '.sidebar a:hover {' in text:
            text = text.replace('.sidebar a:hover {', '}\n.sidebar a i {\n    min-width: 20px;\n    text-align: center;\n}\n\n.sidebar a:hover {')
            updated = True
        else:
            text += '\n.sidebar a i {\n    min-width: 20px;\n    text-align: center;\n}\n'
            updated = True
    if updated:
        css_file.write_text(text, encoding='utf-8')
        updated_css.append(str(css_file))

print('updated_html_count', len(updated_html))
print('updated_html_files', updated_html)
print('updated_css_count', len(updated_css))
print('updated_css_files', updated_css)
