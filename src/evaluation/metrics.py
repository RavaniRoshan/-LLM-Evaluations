"""
Evaluation metrics for LLM outputs.
"""

import numpy as np
from typing import Dict, Any, Optional, List, Union
from dataclasses import dataclass
from abc import ABC, abstractmethod

# Import required packages with error handling
try:
    import nltk
    from nltk.translate.meteor_score import single_meteor_score
    from nltk.tokenize import word_tokenize
    from rouge_score import rouge_scorer
    from sentence_transformers import util
    import torch
    from transformers import AutoTokenizer, AutoModel
    from nltk import download as nltk_download
    
    # Download required NLTK data
    try:
        nltk_download('punkt', quiet=True)
        nltk_download('wordnet', quiet=True)
        nltk_download('omw-1.4', quiet=True)
    except Exception as e:
        print(f"Warning: Could not download NLTK data: {e}")
        
except ImportError as e:
    print(f"Warning: Could not import required packages: {e}")
    print("Please install the required packages using:")
    print("pip install -r requirements.txt")


class BaseMetric(ABC):
    """Base class for all evaluation metrics."""
    
    def __init__(self, name: str, **kwargs):
        """Initialize the metric.
        
        Args:
            name: Name of the metric
            **kwargs: Additional arguments specific to the metric
        """
        self.name = name
        self.kwargs = kwargs
    
    @abstractmethod
    def compute(self, reference: str, candidate: str) -> float:
        """Compute the metric score between reference and candidate texts.
        
        Args:
            reference: Reference text
            candidate: Candidate text to evaluate
            
        Returns:
            float: Score between 0 and 1, where 1 is the best possible score
        """
        pass


class BLEUScore(BaseMetric):
    """BLEU score for evaluating machine translation quality."""
    
    def __init__(self, n_gram: int = 4, **kwargs):
        """Initialize BLEU score calculator.
        
        Args:
            n_gram: Maximum n-gram order to use (typically 4 for BLEU-4)
            **kwargs: Additional arguments for nltk.bleu_score
        """
        super().__init__(f"BLEU-{n_gram}", **kwargs)
        self.n_gram = n_gram
    
    def compute(self, reference: str, candidate: str) -> float:
        """Compute BLEU score between reference and candidate texts."""
        try:
            from nltk.translate.bleu_score import sentence_bleu, SmoothingFunction
            
            ref_tokens = [word_tokenize(reference.lower())]
            cand_tokens = word_tokenize(candidate.lower())
            
            # Use smoothing for short texts
            smoothie = SmoothingFunction().method4
            
            return sentence_bleu(
                ref_tokens,
                cand_tokens,
                weights=tuple(1/self.n_gram for _ in range(self.n_gram)),
                smoothing_function=smoothie
            )
        except Exception as e:
            print(f"Error computing BLEU score: {e}")
            return 0.0


class ROUGEScore(BaseMetric):
    """ROUGE score for evaluating text summarization quality."""
    
    def __init__(self, rouge_type: str = 'rougeL', **kwargs):
        """Initialize ROUGE score calculator.
        
        Args:
            rouge_type: Type of ROUGE score ('rouge1', 'rouge2', 'rougeL')
            **kwargs: Additional arguments for rouge_scorer
        """
        super().__init__(f"ROUGE-{rouge_type.upper()}", **kwargs)
        self.rouge_type = rouge_type
        self.scorer = rouge_scorer.RougeScorer([rouge_type], use_stemmer=True)
    
    def compute(self, reference: str, candidate: str) -> float:
        """Compute ROUGE score between reference and candidate texts."""
        try:
            scores = self.scorer.score(reference, candidate)
            return scores[self.rouge_type].fmeasure
        except Exception as e:
            print(f"Error computing ROUGE score: {e}")
            return 0.0


class BERTScore(BaseMetric):
    """BERTScore for evaluating text generation quality using contextual embeddings."""
    
    def __init__(self, model_name: str = 'all-mpnet-base-v2', **kwargs):
        """Initialize BERTScore calculator.
        
        Args:
            model_name: Name of the sentence-transformers model to use
            **kwargs: Additional arguments for the model
        """
        super().__init__("BERTScore", **kwargs)
        self.model_name = model_name
        self.model = None
        self.tokenizer = None
    
    def _load_model(self):
        """Lazy loading of the model."""
        if self.model is None or self.tokenizer is None:
            from sentence_transformers import SentenceTransformer
            self.model = SentenceTransformer(self.model_name)
    
    def compute(self, reference: str, candidate: str) -> float:
        """Compute BERTScore between reference and candidate texts."""
        try:
            self._load_model()
            
            # Encode the sentences
            embeddings = self.model.encode([reference, candidate])
            
            # Compute cosine similarity
            return float(util.cos_sim(embeddings[0], embeddings[1])[0][0])
            
        except Exception as e:
            print(f"Error computing BERTScore: {e}")
            return 0.0


class ExactMatchScore(BaseMetric):
    """Exact match score for evaluating text generation quality."""
    
    def __init__(self, **kwargs):
        """Initialize exact match score calculator."""
        super().__init__("ExactMatch", **kwargs)
    
    def compute(self, reference: str, candidate: str) -> float:
        """Compute exact match score between reference and candidate texts."""
        return float(reference.strip() == candidate.strip())


class METEORScore(BaseMetric):
    """METEOR score for evaluating machine translation quality.
    
    METEOR (Metric for Evaluation of Translation with Explicit ORdering) is a 
    metric that is based on the harmonic mean of unigram precision and recall, 
    with recall weighted higher than precision.
    """
    
    def __init__(self, **kwargs):
        """Initialize METEOR score calculator."""
        super().__init__("METEOR", **kwargs)
        # Ensure NLTK data is downloaded
        try:
            nltk_download('wordnet', quiet=True)
            nltk_download('omw-1.4', quiet=True)
        except Exception as e:
            print(f"Warning: Could not download NLTK data: {e}")
    
    def compute(self, reference: str, candidate: str) -> float:
        """Compute METEOR score between reference and candidate texts.
        
        Args:
            reference: Reference text
            candidate: Candidate text to evaluate
            
        Returns:
            float: METEOR score between 0 and 1, where 1 is the best possible score
        """
        try:
            # Tokenize the reference and candidate
            ref_tokens = word_tokenize(reference.lower())
            cand_tokens = word_tokenize(candidate.lower())
            
            # Calculate METEOR score
            score = single_meteor_score(
                ref_tokens,
                cand_tokens,
                preprocess=str.lower
            )
            
            return float(score)
            
        except Exception as e:
            print(f"Error computing METEOR score: {e}")
            return 0.0


# Metric factory function
def get_metric(metric_name: str, **kwargs) -> BaseMetric:
    """Factory function to get a metric by name.
    
    Args:
        metric_name: Name of the metric to get ('bleu4', 'rougeL', 'bertscore', 'exact_match', 'meteor')
        **kwargs: Additional arguments to pass to the metric constructor
        
    Returns:
        BaseMetric: An instance of the requested metric
        
    Raises:
        ValueError: If the metric name is not recognized
    """
    metric_map = {
        'bleu4': lambda: BLEUScore(n_gram=4, **kwargs),
        'rougeL': lambda: ROUGEScore(rouge_type='rougeL', **kwargs),
        'bertscore': lambda: BERTScore(**kwargs),
        'exact_match': lambda: ExactMatchScore(**kwargs),
        'meteor': lambda: METEORScore(**kwargs)
    }
    
    if metric_name not in metric_map:
        raise ValueError(f"Unknown metric: {metric_name}. Available metrics: {', '.join(metric_map.keys())}")
    
    return metric_map[metric_name]()
