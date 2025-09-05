"""
Evaluation Metrics Demo
======================

This script demonstrates how to use the evaluation metrics implemented in the LLM Evaluations project.
It shows how to compute various metrics for comparing reference and candidate texts.
"""

import os
import sys
from pathlib import Path

# Add the src directory to the Python path
sys.path.insert(0, str(Path(__file__).parent.parent / "src"))

from evaluation.metrics import (
    BLEUScore,
    ROUGEScore,
    BERTScore,
    ExactMatchScore,
    get_metric
)


def print_metric_scores(metric_name, reference, candidate, score):
    """Print the metric score in a formatted way."""
    print(f"\n{metric_name}:")
    print("-" * (len(metric_name) + 1))
    print(f"Reference: {reference}")
    print(f"Candidate: {candidate}")
    print(f"Score: {score:.4f}")


def main():
    """Main function to demonstrate evaluation metrics."""
    # Example texts
    reference = "The quick brown fox jumps over the lazy dog."
    candidate1 = "A quick brown fox leaps over a sleepy dog."  # Similar meaning
    candidate2 = "The weather is beautiful today, isn't it?"  # Different meaning
    
    print("=" * 80)
    print("LLM Evaluation Metrics Demo")
    print("=" * 80)
    
    # Initialize metrics
    bleu = BLEUScore(n_gram=4)
    rouge = ROUGEScore(rouge_type='rougeL')
    bert_score = BERTScore()
    exact_match = ExactMatchScore()
    
    # Test with similar meaning text
    print("\n" + "=" * 30 + " Similar Meaning " + "=" * 30)
    
    # BLEU Score
    score = bleu.compute(reference, candidate1)
    print_metric_scores("BLEU-4 Score", reference, candidate1, score)
    
    # ROUGE Score
    score = rouge.compute(reference, candidate1)
    print_metric_scores("ROUGE-L Score", reference, candidate1, score)
    
    # BERTScore
    score = bert_score.compute(reference, candidate1)
    print_metric_scores("BERTScore", reference, candidate1, score)
    
    # Exact Match
    score = exact_match.compute(reference, candidate1)
    print_metric_scores("Exact Match", reference, candidate1, score)
    
    # Test with different meaning text
    print("\n" + "=" * 28 + " Different Meaning " + "=" * 28)
    
    # BLEU Score
    score = bleu.compute(reference, candidate2)
    print_metric_scores("BLEU-4 Score", reference, candidate2, score)
    
    # ROUGE Score
    score = rouge.compute(reference, candidate2)
    print_metric_scores("ROUGE-L Score", reference, candidate2, score)
    
    # BERTScore
    score = bert_score.compute(reference, candidate2)
    print_metric_scores("BERTScore", reference, candidate2, score)
    
    # Exact Match
    score = exact_match.compute(reference, candidate2)
    print_metric_scores("Exact Match", reference, candidate2, score)
    
    # Test with identical text
    print("\n" + "=" * 33 + " Identical Text " + "=" * 33)
    
    # BLEU Score
    score = bleu.compute(reference, reference)
    print_metric_scores("BLEU-4 Score", reference, reference, score)
    
    # ROUGE Score
    score = rouge.compute(reference, reference)
    print_metric_scores("ROUGE-L Score", reference, reference, score)
    
    # BERTScore
    score = bert_score.compute(reference, reference)
    print_metric_scores("BERTScore", reference, reference, score)
    
    # Exact Match
    score = exact_match.compute(reference, reference)
    print_metric_scores("Exact Match", reference, reference, score)
    
    # Demonstrate using the metric factory
    print("\n" + "=" * 33 + " Metric Factory " + "=" * 33)
    
    # Get metrics using factory
    metrics = {
        "BLEU-4": get_metric("bleu4"),
        "ROUGE-L": get_metric("rougeL"),
        "BERTScore": get_metric("bertscore"),
        "Exact Match": get_metric("exact_match")
    }
    
    # Compare all metrics
    print(f"\n{'Metric':<15} | {'Score (Similar)':<15} | {'Score (Different)':<15} | {'Score (Identical)':<15}")
    print("-" * 80)
    
    for name, metric in metrics.items():
        score_similar = metric.compute(reference, candidate1)
        score_different = metric.compute(reference, candidate2)
        score_identical = metric.compute(reference, reference)
        
        print(f"{name:<15} | {score_similar:<15.4f} | {score_different:<15.4f} | {score_identical:<15.4f}")


if __name__ == "__main__":
    main()
