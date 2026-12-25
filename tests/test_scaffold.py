"""Tests for scaffold utilities only — no token, no network."""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "unit3"))
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "unit4"))

from retriever import SAMPLE_GUESTS, keyword_search  # noqa: E402
from agent import clean_answer  # noqa: E402


def test_keyword_search_finds_ada():
    results = keyword_search("Tell me about Lady Ada Lovelace", SAMPLE_GUESTS)
    assert results and results[0]["name"] == "Lady Ada Lovelace"


def test_keyword_search_by_topic():
    results = keyword_search("wireless energy pigeons", SAMPLE_GUESTS)
    assert results and results[0]["name"] == "Dr. Nikola Tesla"


def test_keyword_search_no_match():
    assert keyword_search("zzzz qqqq", SAMPLE_GUESTS) == []


def test_clean_answer_strips_prefix():
    assert clean_answer("FINAL ANSWER: 42") == "42"
    assert clean_answer("Final answer: Paris.") == "Paris"


def test_clean_answer_strips_wrappers():
    assert clean_answer('  **"Marie Curie"**  ') == "Marie Curie"
    assert clean_answer("1, 2,  3") == "1, 2, 3"
