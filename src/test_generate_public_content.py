
import unittest
import shutil
import os
from pathlib import Path
from tempfile import TemporaryDirectory
from generate_public_content import *

class TestGenerationPublicContent(unittest.TestCase):

    def setUp(self):
        """
        Create a real temporary directory on the OS for each test
        """
        self.test_dir_obj = TemporaryDirectory()
        self.test_dir = Path(self.test_dir_obj.name)

    def tearDown(self):
        """
        Clean up the temporary directory after each test
        """
        self.test_dir_obj.cleanup()

    def test_delete_files_on_dir(self):
        """Should delete all contents but keep the root folder."""
        # Setup: Create dummy structure
        public = self.test_dir / "public"
        public.mkdir()
        (public / "old_page.html").write_text("old content")
        (public / "old_assets").mkdir()
        
        # Execute
        delete_files_on_dir(str(public))
        
        # Assert
        self.assertTrue(public.exists())
        self.assertEqual(len(list(public.iterdir())), 0)

    def test_clean_non_existent_dir(self):
        """Should create the directory if it's missing """
        target = self.test_dir / "new_folder"
        
        delete_files_on_dir(str(target))
        
        self.assertTrue(target.exists())
        self.assertTrue(target.is_dir())

    def test_handle_permission_error(self):
        """Verifies the function doesn't crash on deletion failure."""
        public = self.test_dir / "public"
        public.mkdir()
        locked_file = public / "locked.txt"
        locked_file.write_text("data")

        # Mock Path.unlink to simulate a locked file/permission error
        from unittest.mock import patch
        with patch.object(Path, 'unlink', side_effect=PermissionError("Locked")):
            # This should print a warning but NOT raise an exception
            try:
                delete_files_on_dir(str(public))
            except PermissionError:
                self.fail("clean_public_dir raised PermissionError unexpectedly!")
        
        # The file should still exist because we mocked a failed deletion
        self.assertTrue(locked_file.exists())

    def test_extract_title_success(self):
        # A valid h1 header
        mark_down = "# This is a simple header"
        output = extract_title(mark_down)
        # Assuming your function uses .strip() to clean the result
        self.assertEqual(output, "This is a simple header")

    def test_extract_title_no_h1(self):
        # Only h2 headers, no h1
        mark_down = "## This is a secondary header\n\nSome content here"
        with self.assertRaises(ValueError) as cm:
             extract_title(mark_down)
        self.assertEqual(str(cm.exception), "No h1 header found in the markdown file")

    def test_extract_title_escaped_hash(self):
        # A hash escaped with a backslash should NOT be detected as a header
        mark_down = "\# This is not a header"
        with self.assertRaises(ValueError) as cm:
             extract_title(mark_down)
        self.assertEqual(str(cm.exception), "No h1 header found in the markdown file")
        
    def test_extract_title_with_leading_newlines(self):
        mark_down = "\n\n\n# Found It"
        self.assertEqual(extract_title(mark_down), "Found It")

    def test_extract_title_ignores_other_headers(self):
        # H1 <<hidden>>/ not at the beggining 
        md = """
        ## Secondary Header
        # The Real Title
        ### Small Header
        """
        self.assertEqual(extract_title(md), "The Real Title")