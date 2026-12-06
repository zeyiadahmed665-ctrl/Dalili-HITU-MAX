import os
import unittest
from unittest.mock import patch

import httpx
import llm
import server


class FakeTokenizer:
    @staticmethod
    def toks(_text):
        return ["paraphrase"]


class FakeEngine:
    def __init__(self):
        self.T = FakeTokenizer()
        self.items = [{
            "id": 11,
            "qs": ["What is the saved campus question?"],
            "ans": "ORIGINAL ANSWER FROM QA JSON",
            "cat": {"id": "faq", "name": "FAQ", "name_en": "FAQ"},
            "it": {},
            "qt": {"paraphrase"},
        }]

    @staticmethod
    def search(_text, _last_id=None):
        return None, []

    def rank(self, _tokens, _intent=None):
        return [(0.5, self.items[0])]

    @staticmethod
    def score(_tokens, _item, _intent=None):
        return 0.5


class FakeResponse:
    status_code = 200

    def __init__(self, text):
        self.text = text

    def json(self):
        return {"candidates": [{"content": {"parts": [{"text": self.text}]}}]}


class StrictFaqTests(unittest.TestCase):
    def test_selector_accepts_only_an_in_range_integer(self):
        candidates = [{"id": 1, "q": "Saved question"}]
        with patch.dict(os.environ, {"GEMINI_API_KEY": "test-key"}):
            with patch("httpx.post", return_value=FakeResponse("0")):
                self.assertEqual(llm.select_match("paraphrase", "en", candidates), 0)
            with patch("httpx.post", return_value=FakeResponse("-1")):
                self.assertIsNone(llm.select_match("unrelated", "en", candidates))
            with patch("httpx.post", return_value=FakeResponse("1")):
                self.assertIsNone(llm.select_match("unrelated", "en", candidates))
            with patch("httpx.post", return_value=FakeResponse("Answer: 0")):
                self.assertIsNone(llm.select_match("paraphrase", "en", candidates))

    def test_selector_fails_closed_without_api_key(self):
        with patch.dict(os.environ, {}, clear=True):
            self.assertIsNone(llm.select_match("question", "en", [{"q": "saved"}]))

    def test_chat_returns_the_original_saved_answer_not_gemini_text(self):
        engine = FakeEngine()
        with (
            patch.object(server, "ENG", {"ar": engine, "en": engine}),
            patch.object(server.llm, "is_configured", return_value=True),
            patch.object(server.llm, "select_match", return_value=0),
            patch.object(server, "small_talk", return_value=None),
            patch.object(server, "overview", return_value=None),
            patch.object(server, "dept_overview", return_value=None),
            patch.object(server, "is_transfer", return_value=False),
            patch.object(server, "is_adm_general", return_value=False),
            patch.object(server, "sugg", return_value=["follow-up"]),
        ):
            result = server.chat(server.Req(
                message="cryptic wording about campus",
                lang="en",
                turn=1,
            ))

        self.assertEqual(result["id"], 11)
        self.assertTrue(result["answer"].endswith("ORIGINAL ANSWER FROM QA JSON"))
        self.assertNotIn("Gemini generated answer", result["answer"])

    def test_year_specific_fee_question_does_not_use_semantic_fallback(self):
        engine = FakeEngine()
        with (
            patch.object(server, "ENG", {"ar": engine, "en": engine}),
            patch.object(server.llm, "is_configured", return_value=True),
            patch.object(server.llm, "select_match") as selector,
            patch.object(server, "small_talk", return_value=None),
            patch.object(server, "overview", return_value=None),
            patch.object(server, "dept_overview", return_value=None),
            patch.object(server, "is_transfer", return_value=False),
            patch.object(server, "is_adm_general", return_value=False),
            patch.object(server, "sugg", return_value=[]),
        ):
            result = server.chat(server.Req(
                message="2027 tuition fees",
                lang="en",
                turn=1,
            ))

        selector.assert_not_called()
        self.assertIn("couldn't find", result["answer"].lower())


if __name__ == "__main__":
    unittest.main()
