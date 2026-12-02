"""Tests for nbclassic HTML templates."""

# Copyright (c) Jupyter Development Team.
# Distributed under the terms of the Modified BSD License.

import gettext
import re

import jinja2

import nbclassic


def _render_page_template(
    *,
    base_url="/",
    default_url="/tree",
    nbclassic_prefix="",
    logged_in=False,
    token="",
):
    env = jinja2.Environment(
        loader=jinja2.FileSystemLoader(nbclassic.DEFAULT_TEMPLATE_PATH_LIST),
        extensions=["jinja2.ext.i18n"],
        autoescape=True,
    )
    translations = gettext.NullTranslations()
    env.install_gettext_translations(translations, newstyle=False)
    env.globals.update(
        nbclassic_path=lambda: nbclassic_prefix,
        show_banner=False,
        static_url=lambda path, include_version=True: (
            f"{base_url}static/nbclassic/{path}"
        ),
    )
    template = env.get_template("page.html")
    return template.render(
        base_url=base_url,
        default_url=default_url,
        version_hash="",
        contents_js_source="services/contents",
        nbjs_translations="{}",
        logged_in=logged_in,
        token=token,
    )


def test_logo_link_uses_nbclassic_path_and_base_url():
    html = _render_page_template(
        base_url="/user/jovyan/",
        default_url="/user/jovyan/tree",
        nbclassic_prefix="/nbclassic",
    )
    # Must not contain malformed nested <div id="ipython_notebook"> tags.
    assert html.count('id="ipython_notebook"') == 1
    match = re.search(r'<div id="ipython_notebook"[^>]*>\s*<a href="([^"]+)"', html)
    assert match is not None
    assert match.group(1) == "/user/jovyan/nbclassic/tree"


def test_logo_link_without_nbclassic_prefix_and_with_token():
    html = _render_page_template(
        base_url="/a@b/",
        default_url="/a@b/lab",
        nbclassic_prefix="",
        logged_in=True,
        token="secret-token",
    )
    assert html.count('id="ipython_notebook"') == 1
    match = re.search(r'<div id="ipython_notebook"[^>]*>\s*<a href="([^"]+)"', html)
    assert match is not None
    assert match.group(1) == "/a@b/tree?token=secret-token"
