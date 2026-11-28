import unittest
from ..app import MetaInfoTracker, MetaInfoParsingException

class TestMetaIngoTracker(unittest.TestCase):
    def test_file_not_found(self):
        metainfo_tracker = MetaInfoTracker()

        self.assertRaises(MetaInfoParsingException, lambda: metainfo_tracker.parse_metainfo_file(""))

    def test_parsed_file(self):
        metainfo_tracker = MetaInfoTracker()

        res = metainfo_tracker.parse_metainfo_file(path=r"logic\meta_info_tracker\tests\big-buck-bunny.torrent")

        self.assertIsInstance(res, dict)
        
        self.assertIn(b'info', res)
        self.assertIn(b'announce', res)
        