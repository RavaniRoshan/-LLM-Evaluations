""
Tests for the METEOR metric implementation.
"""

import pytest
from src.evaluation.metrics import METEORScore

class TestMETEORScore:
    """Tests for METEOR score metric."""
    
    @pytest.fixture
    def meteor(self):
        return METEORScore()
    
    def test_perfect_match(self, meteor):
        """Test that identical strings get a perfect METEOR score."""
        text = "This is a test sentence."
        assert meteor.compute(text, text) == pytest.approx(1.0, abs=1e-3)
    
    def test_no_overlap(self, meteor):
        """Test that completely different strings get a low score."""
        score = meteor.compute("Hello world", "Goodbye everyone")
        assert 0.0 <= score < 0.3  # Should be low but not exactly 0
    
    def test_partial_match(self, meteor):
        """Test partial matching with some word overlap."""
        ref = "The cat sat on the mat"
        cand = "The cat is on the mat"
        score = meteor.compute(ref, cand)
        assert 0.5 < score < 1.0  # Should be relatively high but not perfect
    
    def test_synonym_matching(self, meteor):
        """Test that METEOR recognizes synonyms."""
        ref = "The cat is happy"
        cand = "The feline is joyful"
        score = meteor.compute(ref, cand)
        assert score > 0.5  # Should recognize some similarity
    
    def test_empty_input(self, meteor):
        """Test METEOR with empty strings."""
        # Empty candidate
        assert meteor.compute("Some text", "") == 0.0
        # Empty reference
        assert meteor.compute("", "Some text") == 0.0
        # Both empty
        assert meteor.compute("", "") == 0.0
    
    def test_whitespace_handling(self, meteor):
        """Test that whitespace differences don't affect the score."""
        ref = "The cat sat on the mat."
        cand1 = "The cat sat on the mat."
        cand2 = "  The   cat sat on the mat.  "
        
        score1 = meteor.compute(ref, cand1)
        score2 = meteor.compute(ref, cand2)
        
        # Should be very close or equal
        assert abs(score1 - score2) < 1e-6
    
    def test_case_insensitivity(self, meteor):
        """Test that METEOR is case-insensitive."""
        ref = "The cat sat on the mat."
        cand = "THE CAT SAT ON THE MAT."
        
        score = meteor.compute(ref, cand)
        assert score > 0.9  # Should be very close to 1.0


class TestMETEORIntegration:
    """Integration tests for METEOR metric."""
    
    def test_metric_factory(self):
        """Test getting METEOR metric from factory."""
        from src.evaluation.metrics import get_metric
        
        meteor = get_metric("meteor")
        assert isinstance(meteor, METEORScore)
        
        # Test it works
        score = meteor.compute("Hello world", "Hello world")
        assert score == pytest.approx(1.0, abs=1e-3)
