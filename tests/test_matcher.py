import sys
import os
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

import unittest
from app.preprocessor import preprocess_text
from app.matcher import calculate_match
from app.skill_extractor import extract_skills, DEFAULT_SKILLS


class TestPreprocessor(unittest.TestCase):

    def test_lowercases_text(self):
        result = preprocess_text("Python DEVELOPER")
        self.assertEqual(result, result.lower())

    def test_removes_stop_words(self):
        result = preprocess_text("I am a developer")
        self.assertNotIn(" am ", f" {result} ")
        self.assertNotIn(" a ", f" {result} ")

    def test_returns_string(self):
        result = preprocess_text("Machine learning engineer")
        self.assertIsInstance(result, str)

    def test_handles_empty_string(self):
        result = preprocess_text("")
        self.assertEqual(result, "")


class TestSkillExtractor(unittest.TestCase):

    def test_finds_python(self):
        skills = extract_skills("Proficient in Python and Flask", DEFAULT_SKILLS)
        self.assertIn('python', skills)
        self.assertIn('flask', skills)

    def test_case_insensitive(self):
        skills = extract_skills("Experience with MACHINE LEARNING", DEFAULT_SKILLS)
        self.assertIn('machine learning', skills)

    def test_no_false_positives(self):
        skills = extract_skills("I enjoy cooking and gardening", DEFAULT_SKILLS)
        self.assertEqual(len(skills), 0)


class TestMatcher(unittest.TestCase):

    RESUME = """
    Python developer with 2 years experience. Built REST APIs using Flask and FastAPI.
    Used pandas and scikit-learn for data analysis and machine learning projects.
    Familiar with SQL, PostgreSQL, and MongoDB. Worked with Git and Docker.
    """

    JD = """
    Looking for a Python developer. Must know Flask, REST API design, and SQL.
    Experience with machine learning and scikit-learn is preferred.
    Knowledge of Docker and Git required.
    """

    def test_returns_dict_with_required_keys(self):
        result = calculate_match(self.RESUME, self.JD)
        required = ['match_score', 'matching_skills', 'missing_skills',
                    'extra_skills', 'recommendations', 'score_label']
        for key in required:
            self.assertIn(key, result)

    def test_score_between_0_and_100(self):
        result = calculate_match(self.RESUME, self.JD)
        self.assertGreaterEqual(result['match_score'], 0)
        self.assertLessEqual(result['match_score'], 100)

    def test_matching_skills_is_list(self):
        result = calculate_match(self.RESUME, self.JD)
        self.assertIsInstance(result['matching_skills'], list)

    def test_high_similarity_for_identical_texts(self):
        result = calculate_match(self.RESUME, self.RESUME)
        self.assertGreater(result['match_score'], 90)

    def test_low_similarity_for_unrelated_texts(self):
        result = calculate_match(
            "I enjoy painting watercolours and hiking in mountains.",
            "Kubernetes cluster management and Terraform IaC experience required."
        )
        self.assertLess(result['match_score'], 30)


if __name__ == '__main__':
    unittest.main()
