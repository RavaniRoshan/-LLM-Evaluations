"""
Tests for evaluation metrics.
"""

import pytest
from src.evaluation.metrics import (
    BLEUScore, 
    ROUGEScore, 
    BERTScore, 
    ExactMatchScore,
    get_metric
)


class TestBLEUScore:
    """Tests for BLEU score metric."""
    
    @pytest.fixture
    def bleu(self):
        return BLEUScore(n_gram=4)
    
    def test_perfect_match(self, bleu):
        """Test that identical strings get a perfect BLEU score."""
        text = "This is a test sentence."
        assert bleu.compute(text, text) == pytest.approx(1.0, abs=1e-3)
    
    def test_no_overlap(self, bleu):
        """Test that completely different strings get a score of 0."""
        assert bleu.compute("Hello world", "Goodbye everyone") == 0.0
    
    def test_partial_match(self, bleu):
        """Test partial matching with some n-gram overlap."""
        ref = "The cat sat on the mat"
        cand = "The cat is on the mat"
        score = bleu.compute(ref, cand)
        assert 0.0 < score < 1.0


class TestROUGEScore:
    """Tests for ROUGE score metric."""
    
    @pytest.fixture(params=['rouge1', 'rouge2', 'rougeL'])
    def rouge(self, request):
        return ROUGEScore(rouge_type=request.param)
    
    def test_perfect_match(self, rouge):
        """Test that identical strings get a perfect ROUGE score."""
        text = "This is a test sentence."
        assert rouge.compute(text, text) == pytest.approx(1.0, abs=1e-3)
    
    def test_no_overlap(self, rouge):
        """Test that completely different strings get a score of 0."""
        assert rouge.compute("Hello world", "Goodbye everyone") == 0.0
    
    def test_partial_match(self, rouge):
        """Test partial matching with some n-gram overlap."""
        ref = "The cat sat on the mat"
        cand = "The cat is on the mat"
        score = rouge.compute(ref, cand)
        assert 0.0 < score < 1.0


class TestBERTScore:
    """Tests for BERTScore metric."""
    
    @pytest.fixture
    def bert_score(self):
        return BERTScore()
    
    def test_perfect_match(self, bert_score):
        """Test that identical strings get a high BERTScore."""
        text = "This is a test sentence."
        assert bert_score.compute(text, text) == pytest.approx(1.0, abs=0.1)
    
    def test_semantic_similarity(self, bert_score):
        """Test that semantically similar sentences get high scores."""
        s1 = "The cat sat on the mat"
        s2 = "The feline was sitting on the rug"
        score = bert_score.compute(s1, s2)
        assert score > 0.7  # Should be quite high for similar meanings


class TestExactMatchScore:
    """Tests for Exact Match metric."""
    
    @pytest.fixture
    def em_score(self):
        return ExactMatchScore()
    
    def test_exact_match(self, em_score):
        """Test that identical strings get a score of 1."""
        text = "This is a test sentence."
        assert em_score.compute(text, text) == 1.0
    
    def test_case_insensitive(self, em_score):
        """Test that case differences don't affect exact match."""
        assert em_score.compute("Hello World", "hello world") == 0.0
    
    def test_whitespace_insensitive(self, em_score):
        """Test that whitespace differences don't affect exact match."""
        assert em_score.compute("hello world", "  hello   world  ") == 0.0


class TestGetMetric:
    """Tests for the metric factory function."""
    
    def test_get_bleu_metric(self):
        """Test getting a BLEU metric."""
        metric = get_metric("bleu4")
        assert isinstance(metric, BLEUScore)
        assert metric.n_gram == 4
    
    def test_get_rouge_metric(self):
        """Test getting a ROUGE metric."""
        metric = get_metric("rougeL")
        assert isinstance(metric, ROUGEScore)
        assert metric.rouge_type == "rougeL"
    
    def test_get_bertscore_metric(self):
        """Test getting a BERTScore metric."""
        metric = get_metric("bertscore")
        assert isinstance(metric, BERTScore)
    
    def test_get_exact_match_metric(self):
        """Test getting an Exact Match metric."""
        metric = get_metric("exact_match")
        assert isinstance(metric, ExactMatchScore)
    
    def test_unknown_metric(self):
        """Test that an unknown metric raises an error."""
        with pytest.raises(ValueError):
            get_metric("unknown_metric")
