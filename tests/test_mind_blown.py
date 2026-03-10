import unittest

from src.mind_blown import codex_countdown, render_story


class TestMindBlownDemo(unittest.TestCase):
    def test_countdown_has_four_lines(self):
        self.assertEqual(len(codex_countdown("Ada")), 4)

    def test_last_line_is_personalized_and_uppercase(self):
        self.assertEqual(
            codex_countdown("Ada")[-1],
            "LIFTOFF, ADA! Codex + GitHub just shipped your first tested feature.",
        )

    def test_blank_name_falls_back_to_friend(self):
        self.assertIn("FRIEND", codex_countdown("   ")[-1])

    def test_render_story_includes_all_lines(self):
        story = render_story("Sam")
        self.assertIn("T-3 🚀", story)
        self.assertIn("LIFTOFF, SAM!", story)


if __name__ == "__main__":
    unittest.main()
