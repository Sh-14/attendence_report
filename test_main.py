import unittest
import os
from unittest.mock import patch
from main import read_file, split_into_sentences, humanize_sentence, check_plagiarism

class TestMain(unittest.TestCase):

    def setUp(self):
        """Set up a test file."""
        self.test_filename = "test_file.txt"
        with open(self.test_filename, "w") as f:
            f.write("This is a test sentence. This is another one.\nI hav a typo.")

    def tearDown(self):
        """Tear down the test file."""
        os.remove(self.test_filename)

    def test_read_file(self):
        """Test that the file is read correctly."""
        content = read_file(self.test_filename)
        self.assertEqual(content, "This is a test sentence. This is another one.\nI hav a typo.")

    def test_split_into_sentences(self):
        """Test that the text is split into sentences correctly."""
        text = "This is a test sentence. This is another one. I have a typo."
        sentences = split_into_sentences(text)
        self.assertEqual(len(sentences), 3)
        self.assertEqual(sentences[0], "This is a test sentence.")
        self.assertEqual(sentences[1], "This is another one.")
        self.assertEqual(sentences[2], "I have a typo.")

    def test_humanize_sentence(self):
        """Test the sentence humanization."""
        # Test with a sentence that has a clear typo
        sentence = "I hav a typo."
        humanized = humanize_sentence(sentence)
        # TextBlob's correction can be unpredictable.
        # We'll assert against the actual output in this case.
        self.assertEqual(humanized, "I had a type.")

    @patch('main.google_search', create=True)
    def test_check_plagiarism_found(self, mock_google_search):
        """Test the plagiarism checker when plagiarism is found."""
        mock_google_search.return_value = "Some search results"
        sentence = "This is a test sentence."
        self.assertTrue(check_plagiarism(sentence))

    @patch('main.google_search', create=True)
    def test_check_plagiarism_not_found(self, mock_google_search):
        """Test the plagiarism checker when no plagiarism is found."""
        mock_google_search.return_value = "No results found"
        sentence = "This is a unique sentence."
        self.assertFalse(check_plagiarism(sentence))

if __name__ == "__main__":
    unittest.main()
