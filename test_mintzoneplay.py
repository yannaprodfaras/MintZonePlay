# test_mintzoneplay.py
"""
Tests for MintZonePlay module.
"""

import unittest
from mintzoneplay import MintZonePlay

class TestMintZonePlay(unittest.TestCase):
    """Test cases for MintZonePlay class."""
    
    def test_initialization(self):
        """Test class initialization."""
        instance = MintZonePlay()
        self.assertIsInstance(instance, MintZonePlay)
        
    def test_run_method(self):
        """Test the run method."""
        instance = MintZonePlay()
        self.assertTrue(instance.run())

if __name__ == "__main__":
    unittest.main()
