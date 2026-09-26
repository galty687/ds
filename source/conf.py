# Configuration file for the Sphinx documentation builder.
#
# For the full list of built-in configuration values, see the documentation:
# https://www.sphinx-doc.org/en/master/usage/configuration.html

# -- Project information -----------------------------------------------------
# https://www.sphinx-doc.org/en/master/usage/configuration.html#project-information

from enum import auto
from pathlib import Path


# -- 课程年份与往届归档 -------------------------------------------------------
# 当前课程在 source/，发布到 docs/（网站根目录）；
# 往届课程在 Archives/<年份>/（归档时整份复制的 source/），发布到 docs/<年份>/。
# 归档时本文件随 source/ 一起复制过去；位于 Archives/<年份>/ 下时，自动按“归档”模式构建。

CURRENT_YEAR = '2026'  # 每年归档旧课程后，改成新学年

_here = Path(__file__).resolve().parent
is_archive = _here.parent.name.lower() == 'archives'
course_year = _here.name if is_archive else CURRENT_YEAR
_archives_dir = _here.parent if is_archive else _here.parent / 'Archives'
archive_years = sorted(
    (p.name for p in _archives_dir.glob('[0-9][0-9][0-9][0-9]') if (p / 'conf.py').is_file()),
    reverse=True,
)


project = 'data visulization'
copyright = f'{course_year}, Zhijun Gao'
author = 'Zhijun Gao'
release = '0.9'

# -- General configuration ---------------------------------------------------
# https://www.sphinx-doc.org/en/master/usage/configuration.html#general-configuration

extensions = []

templates_path = ['_templates']
extensions = [
    'sphinx.ext.githubpages',
    'sphinx.ext.todo',
    'sphinx_comments',
    'sphinx_copybutton',
    'myst_parser',
]

language = 'zh'

# -- Options for HTML output -------------------------------------------------
# https://www.sphinx-doc.org/en/master/usage/configuration.html#options-for-html-output

html_theme = 'shibuya'
html_static_path = ['_static']
html_css_files = [
    'css/custom.css'
]



# html_theme_options = {
#   "accent_color": "grass",
#   "dark_code": auto,
# }

html_extra_path = [] if is_archive else ['CNAME']  # CNAME 只放在网站根目录
# sphinx.ext.githubpages 每次构建都会按 html_baseurl 写入或删除 docs/CNAME，
# 不设置的话，无改动的重复构建会把 CNAME 删掉，导致自定义域名失效
html_baseurl = '' if is_archive else 'https://dv.gaozhijun.me/'

# 页眉右侧的年份切换菜单（shibuya 主题的 versions 下拉框）
html_context = {
    'current_version': course_year,
    'versions': [('最新课程' if is_archive else f'{CURRENT_YEAR}（当前）', '/')]
                + [(year, f'/{year}/') for year in archive_years],
}

# 往届归档的每一页顶部显示提示横幅
html_theme_options = {}
if is_archive:
    html_theme_options['announcement'] = (
        f'这是 {course_year} 年的课程归档，内容不再更新。'
        '最新课程请访问 <a href="/">dv.gaozhijun.me</a>'
    )

#Google Analytics


def setup(app):
    app.add_js_file(
        'https://www.googletagmanager.com/gtag/js?id=G-YSF8MXKHBM',
        **{'async': 'async'}
    )
    app.add_js_file(None, body=r"""
window.dataLayer = window.dataLayer || [];
function gtag(){dataLayer.push(arguments);}
gtag('js', new Date());
gtag('config', 'G-YSF8MXKHBM');
""")
