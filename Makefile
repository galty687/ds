# Minimal makefile for Sphinx documentation
#

# You can set these variables from the command line, and also
# from the environment for the first two.
SPHINXOPTS    ?=
SPHINXBUILD   ?= sphinx-build
SOURCEDIR     = source
BUILDDIR      = build

# Put it first so that "make" without argument is like "make help".
help:
	@$(SPHINXBUILD) -M help "$(SOURCEDIR)" "$(BUILDDIR)" $(SPHINXOPTS) $(O)

.PHONY: help Makefile site archive archive-html

# ---- 课程网站（GitHub Pages 从 docs/ 发布到 dv.gaozhijun.me）----
# make site                    构建当前课程 source/ -> docs/
# make archive YEAR=2026       把当前 source/ 复制到 Archives/2026/ 并构建到 docs/2026/
# make archive-html YEAR=2025  重新构建某一年的归档 Archives/2025/ -> docs/2025/

site:
	@$(SPHINXBUILD) -b html "$(SOURCEDIR)" docs $(SPHINXOPTS) $(O)

archive:
	@echo "$(YEAR)" | grep -qE '^[0-9]{4}$$' || { echo "用法：make archive YEAR=2026"; exit 1; }
	@test ! -e "Archives/$(YEAR)" || { echo "Archives/$(YEAR) 已存在"; exit 1; }
	rsync -a --exclude CNAME --exclude .DS_Store "$(SOURCEDIR)/" "Archives/$(YEAR)/"
	@$(MAKE) archive-html YEAR=$(YEAR)
	@echo "已归档到 docs/$(YEAR)/。接下来把 source/conf.py 里的 CURRENT_YEAR 改成新学年，再运行 make site"

archive-html:
	@test -n "$(YEAR)" -a -f "Archives/$(YEAR)/conf.py" || { echo "用法：make archive-html YEAR=2025"; exit 1; }
	@$(SPHINXBUILD) -b html -d "build/doctrees/$(YEAR)" "Archives/$(YEAR)" "docs/$(YEAR)" $(SPHINXOPTS) $(O)

# Catch-all target: route all unknown targets to Sphinx using the new
# "make mode" option.  $(O) is meant as a shortcut for $(SPHINXOPTS).
%: Makefile
	@$(SPHINXBUILD) -M $@ "$(SOURCEDIR)" "$(BUILDDIR)" $(SPHINXOPTS) $(O)
