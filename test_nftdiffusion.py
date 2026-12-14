# test_nftdiffusion.py
"""
Tests for NFTDiffusion module.
"""

import unittest
from nftdiffusion import NFTDiffusion

class TestNFTDiffusion(unittest.TestCase):
    """Test cases for NFTDiffusion class."""
    
    def test_initialization(self):
        """Test class initialization."""
        instance = NFTDiffusion()
        self.assertIsInstance(instance, NFTDiffusion)
        
    def test_run_method(self):
        """Test the run method."""
        instance = NFTDiffusion()
        self.assertTrue(instance.run())

if __name__ == "__main__":
    unittest.main()
