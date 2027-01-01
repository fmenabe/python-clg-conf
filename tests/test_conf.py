import os
import shutil
import tempfile
import unittest

from clg.conf.src import CLGConfigError, Config


class CommandFileTests(unittest.TestCase):
    def setUp(self):
        self.directory = tempfile.mkdtemp()
        self.addCleanup(shutil.rmtree, self.directory)
        self.path = os.path.join(self.directory, 'add.yml')
        self.config = Config()
        self.config.LIMIT = 10

    def load(self, text):
        with open(self.path, 'w') as stream:
            stream.write(text)
        self.config.load_dir(self.directory, {'subparsers': {'add': {}}}, ['add'])

    def test_empty_command_file_keeps_defaults(self):
        self.load('')
        self.assertEqual(self.config, {'LIMIT': 10})

    def test_comment_only_command_file_keeps_defaults(self):
        self.load('# Use the defaults\n')
        self.assertEqual(self.config, {'LIMIT': 10})

    def test_command_file_can_override_defaults(self):
        self.load('limit: 0\n')
        self.assertEqual(self.config.LIMIT, 0)

    def test_invalid_yaml_is_still_reported(self):
        with self.assertRaises(CLGConfigError):
            self.load('limit: [')
