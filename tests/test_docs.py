"""Offline tests for the local-ai-authors-manual project.

These tests verify the documentation structure and content are present
and can be processed without network access.
"""

import os
import pathlib

import pytest


DOCS_DIR = pathlib.Path("docs")
HTML_DIR = pathlib.Path("site")


@pytest.fixture(scope="session")
def doc_files():
    """Provide paths to all Markdown doc files."""
    return sorted(DOCS_DIR.glob("*.md"))


@pytest.fixture(scope="session")
def html_file():
    """Provide path to the HTML index file."""
    return HTML_DIR / "index.html"


@pytest.mark.parametrize("doc_path", [p for p in pathlib.Path("docs").glob("*.md")])
def test_doc_has_content(doc_path):
    """Each doc file must have substantial content (at least 200 words)."""
    text = doc_path.read_text(encoding="utf-8")
    word_count = len(text.split())
    assert word_count >= 200, f"{doc_path.name} has only {word_count} words, need at least 200"


def test_three_docs_exist(doc_files):
    """At least 3 doc files must exist."""
    assert len(doc_files) >= 3, "Need at least 3 documentation files"


def test_docs_exceed_3000_words_total(doc_files):
    """Total word count across all docs must exceed 3000."""
    total_words = sum(len(p.read_text(encoding="utf-8").split()) for p in doc_files)
    assert total_words >= 3000, f"Total {total_words} words < 3000 required"


def test_html_index_exists(html_file):
    """The HTML index file must exist."""
    assert html_file.is_file(), "site/index.html must exist"


def test_html_has_links_to_docs(html_file):
    """HTML index must contain working links to all doc files."""
    content = html_file.read_text(encoding="utf-8")
    for doc_path in pathlib.Path("docs").glob("*.md"):
        link = f"docs/{doc_path.name}"
        assert link in content, f"HTML must contain link to {link}"


def test_license_file_exists():
    """MIT LICENSE file must exist with correct copyright."""
    license_path = pathlib.Path("LICENSE")
    assert license_path.is_file(), "LICENSE file must exist"
    text = license_path.read_text(encoding="utf-8")
    assert "Asdale Dynamics, LLC" in text, "LICENSE must credit Asdale Dynamics, LLC"
    assert "Copyright (c) 2026 Asdale Dynamics, LLC" in text, "LICENSE must have exact copyright line"


def test_readme_has_usage_section():
    """README.md must have a Usage section with copy-paste commands."""
    readme_path = pathlib.Path("README.md")
    assert readme_path.is_file(), "README.md must exist"
    text = readme_path.read_text(encoding="utf-8")
    assert "Usage" in text, "README.md must have a Usage section"
    assert "copy-paste" in text.lower() or "command" in text.lower(), \
        "Usage section must contain copy-paste commands"


def test_idea_md_exists_and_has_verdict():
    """idea.md must exist and have VERDICT: BUILD."""
    idea_path = pathlib.Path("idea.md")
    assert idea_path.is_file(), "idea.md must exist"
    text = idea_path.read_text(encoding="utf-8")
    assert "VERDICT: BUILD" in text, "idea.md must have VERDICT: BUILD"