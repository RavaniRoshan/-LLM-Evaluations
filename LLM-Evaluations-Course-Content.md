# LLM Evaluations Crash Course - Complete Course Content

## Course Overview
This comprehensive course teaches AI engineers how to implement systematic evaluation processes for Large Language Models (LLMs) in production environments.

---

## Module 1: Introduction to LLM Evaluations

### Slide 1.1: Course Title
**LLM Evaluations Crash Course for AI Engineers**
- *Building Production-Ready AI Systems*
- Instructor: [Your Name]

### Slide 1.2: What You'll Learn
- ✅ Why LLM evaluations are critical for production AI
- ✅ The 3-level evaluation framework
- ✅ Essential metrics and measurement techniques  
- ✅ Implementation of automated testing pipelines
- ✅ A/B testing for LLM applications
- ✅ Common pitfalls and how to avoid them

### Slide 1.3: The LLM Evaluation Challenge
**Why Traditional Testing Falls Short:**
- Non-deterministic outputs
- Subjective quality measures
- Context-dependent performance
- Scale and cost considerations
- Real-world vs. benchmark performance gaps

### Written Content 1.1: The Critical Need for LLM Evaluations

Large Language Models have transformed the AI landscape, but their deployment in production systems presents unique challenges that traditional software testing cannot address. Unlike deterministic software functions that produce consistent outputs for given inputs, LLMs generate probabilistic responses that vary across runs, making evaluation a complex endeavor.

The stakes are particularly high in enterprise applications where LLM failures can impact customer experience, business outcomes, and organizational reputation. Consider a customer service chatbot that occasionally provides incorrect information, or a code generation tool that introduces security vulnerabilities. Without systematic evaluation, these issues may go undetected until they cause significant problems.

Modern LLM evaluation encompasses three critical dimensions: **correctness** (does the output match expected behavior?), **quality** (is the output useful and well-formed?), and **safety** (does the output avoid harmful or biased content?). Traditional metrics like accuracy scores are insufficient for capturing the nuanced performance characteristics that matter in real-world deployments.

---

## Module 2: Core Challenges in LLM Development

### Slide 2.1: The Development Lifecycle Problem
**Traditional Software Development:**
```
Code → Test → Deploy → Monitor
```

**LLM Development Reality:**
```
Prompt → ???Evaluate??? → Deploy → Hope for the best
```

### Slide 2.2: Key Challenges
1. **Output Variability**
   - Same input, different outputs
   - Temperature and sampling effects
   - Model version differences

2. **Subjective Quality Assessment** 
   - What constitutes "good" output?
   - Domain expertise requirements
   - User preference variations

3. **Scalability Issues**
   - Manual evaluation doesn't scale
   - Cost of human reviewers
   - Time-to-feedback loops

4. **Context Dependency**
   - Performance varies by domain
   - Task-specific requirements
   - User intent interpretation

### Written Content 2.1: Understanding LLM Development Challenges

The fundamental challenge in LLM development stems from the probabilistic nature of these systems. Unlike traditional software where a function `add(2, 3)` always returns `5`, an LLM asked to "summarize this article" might produce dozens of valid but different summaries. This variability creates a cascade of evaluation challenges that teams must address systematically.

**The Measurement Problem:** Traditional software metrics rely on binary pass/fail criteria, but LLM outputs exist on a spectrum of quality. A summary might be factually correct but poorly written, or beautifully crafted but missing key points. This requires developing multidimensional evaluation frameworks that can capture these nuances.

**The Scale Problem:** Manual evaluation by subject matter experts is thorough but doesn't scale. A single model serving thousands of users daily might generate millions of outputs, making human review impractical. Teams need automated evaluation systems that can provide reliable quality signals at scale.

**The Context Problem:** LLM performance is highly dependent on the specific use case, domain, and user context. A model that excels at creative writing might struggle with technical documentation, and a system optimized for customer support might fail at content generation. This necessitates task-specific evaluation strategies rather than one-size-fits-all approaches.

---

## Module 3: The Analyze, Measure, Improve Cycle

### Slide 3.1: The AMI Framework
```
┌─────────────┐     ┌─────────────┐     ┌─────────────┐
│   ANALYZE   │────▶│   MEASURE   │────▶│   IMPROVE   │
│  Understand │     │  Quantify   │     │  Optimize   │
│   Problem   │     │ Performance │     │  Solution   │
└─────────────┘     └─────────────┘     └─────────────┘
       ▲                                         │
       │                                         │
       └─────────────────────────────────────────┘
```

### Slide 3.2: ANALYZE Phase
**Understand Your Problem:**
- Define success criteria
- Identify failure modes
- Map user journeys
- Establish baseline metrics

**Key Questions:**
- What does success look like?
- Who are your users?
- What are the edge cases?
- How do you currently measure quality?

### Slide 3.3: MEASURE Phase  
**Quantify Performance:**
- Automated metrics implementation
- Human evaluation protocols
- Statistical significance testing
- Performance tracking systems

**Measurement Types:**
- Reference-based metrics (BLEU, ROUGE)
- Reference-free metrics (perplexity, coherence)
- Human preference scores
- Task-specific metrics

### Slide 3.4: IMPROVE Phase
**Optimize Your Solution:**
- Prompt engineering iterations
- Model fine-tuning
- Architecture improvements
- Training data enhancement

**Improvement Strategies:**
- Few-shot learning examples
- Chain-of-thought prompting
- Output formatting constraints  
- Retrieval-augmented generation

### Written Content 3.1: Implementing the AMI Cycle

The Analyze-Measure-Improve (AMI) cycle provides a structured approach to LLM development that mirrors scientific methodology. This iterative framework ensures that improvements are data-driven rather than based on intuition alone.

**The Analyze Phase** begins with clearly defining what success looks like for your specific use case. This involves creating detailed user personas, mapping out typical interaction patterns, and identifying potential failure modes. For example, a customer service chatbot might need to handle complaints, provide product information, and escalate complex issues appropriately. Each of these scenarios requires different success criteria and evaluation approaches.

**The Measure Phase** translates qualitative success criteria into quantifiable metrics. This is where teams often struggle, as traditional metrics like BLEU scores may not capture what actually matters to users. A comprehensive measurement strategy combines automated metrics (for scale), human evaluations (for quality), and user feedback (for real-world performance). The key is selecting metrics that directly correlate with business outcomes.

**The Improve Phase** focuses on systematic optimization based on measurement insights. Rather than random experimentation, improvements should target specific weaknesses identified through evaluation. This might involve prompt engineering for better instruction following, fine-tuning for domain adaptation, or architectural changes for improved reasoning capabilities.

---

## Module 4: Level 1 Evaluation - Unit Tests for LLMs

### Slide 4.1: Unit Testing Philosophy
**Traditional Unit Test:**
```python
def test_add():
    assert add(2, 3) == 5
```

**LLM Unit Test:**
```python  
def test_summarization():
    output = summarize(article)
    assert is_factually_correct(output)
    assert length(output) < max_length
    assert contains_key_points(output, article)
```

### Slide 4.2: LLM Unit Test Components
1. **Input Specification**
   - Test prompts and contexts
   - Parameter settings
   - Expected behavior description

2. **Output Validation**  
   - Format requirements
   - Content quality checks
   - Boundary condition handling

3. **Performance Criteria**
   - Response time limits
   - Resource usage constraints
   - Cost thresholds

### Slide 4.3: Automated Testing Framework
**pytest + LLM Evaluation:**
```python
import pytest
from deepeval.test_case import LLMTestCase
from deepeval.metrics import AnswerRelevancyMetric

@pytest.mark.parametrize("test_case", test_cases)
def test_llm_responses(test_case):
    metric = AnswerRelevancyMetric()
    assert_test(test_case, [metric])
```

### Code Example 4.1: Basic LLM Unit Test Structure

```python
import pytest
import json
from typing import List, Dict
from dataclasses import dataclass
from llm_evaluator import LLMEvaluator, evaluate_response

@dataclass
class TestCase:
    input_prompt: str
    expected_criteria: Dict[str, any]
    test_name: str
    category: str

class LLMUnitTester:
    def __init__(self, model_config: Dict):
        self.evaluator = LLMEvaluator(model_config)
    
    def load_test_cases(self, test_file: str) -> List[TestCase]:
        """Load test cases from JSON file"""
        with open(test_file, 'r') as f:
            data = json.load(f)
        
        return [
            TestCase(
                input_prompt=case['input'],
                expected_criteria=case['criteria'],
                test_name=case['name'],
                category=case['category']
            ) for case in data['test_cases']
        ]
    
    def run_unit_test(self, test_case: TestCase) -> Dict[str, any]:
        """Execute a single unit test"""
        response = self.evaluator.generate(test_case.input_prompt)
        
        results = {
            'test_name': test_case.test_name,
            'input': test_case.input_prompt,
            'output': response,
            'passed': True,
            'failures': []
        }
        
        # Check format requirements
        if 'max_length' in test_case.expected_criteria:
            max_len = test_case.expected_criteria['max_length']
            if len(response.split()) > max_len:
                results['passed'] = False
                results['failures'].append(f"Exceeds max length: {len(response.split())} > {max_len}")
        
        # Check content requirements
        if 'must_contain' in test_case.expected_criteria:
            required_terms = test_case.expected_criteria['must_contain']
            for term in required_terms:
                if term.lower() not in response.lower():
                    results['passed'] = False
                    results['failures'].append(f"Missing required term: {term}")
        
        # Check format requirements
        if 'format' in test_case.expected_criteria:
            expected_format = test_case.expected_criteria['format']
            if not self._validate_format(response, expected_format):
                results['passed'] = False
                results['failures'].append(f"Invalid format. Expected: {expected_format}")
        
        return results
    
    def _validate_format(self, response: str, expected_format: str) -> bool:
        """Validate response format"""
        if expected_format == 'json':
            try:
                json.loads(response)
                return True
            except json.JSONDecodeError:
                return False
        elif expected_format == 'bulleted_list':
            lines = response.strip().split('\n')
            return all(line.strip().startswith(('•', '-', '*')) for line in lines if line.strip())
        return True

# Example test cases file (test_cases.json)
test_cases_example = {
    "test_cases": [
        {
            "name": "short_summary_test",
            "category": "summarization", 
            "input": "Summarize the following article in exactly 50 words: [ARTICLE_TEXT_HERE]",
            "criteria": {
                "max_length": 55,
                "must_contain": ["key", "important"],
                "format": "paragraph"
            }
        },
        {
            "name": "json_response_test",
            "category": "structured_output",
            "input": "Extract key information and return as JSON: [TEXT_HERE]", 
            "criteria": {
                "format": "json",
                "must_contain": ["name", "date"]
            }
        }
    ]
}

# pytest integration
@pytest.fixture
def llm_tester():
    config = {"model": "gpt-4", "temperature": 0.1}
    return LLMUnitTester(config)

@pytest.fixture  
def test_cases(llm_tester):
    return llm_tester.load_test_cases('test_cases.json')

@pytest.mark.parametrize("test_case", test_cases)
def test_llm_unit(llm_tester, test_case):
    result = llm_tester.run_unit_test(test_case)
    
    assert result['passed'], f"Test failed: {result['failures']}"
    
    # Log additional metrics for analysis
    print(f"Test: {result['test_name']}")
    print(f"Input length: {len(result['input'].split())} words")
    print(f"Output length: {len(result['output'].split())} words")
```

### Written Content 4.1: Implementing Unit Tests for LLMs

Unit testing forms the foundation of reliable LLM evaluation by establishing automated checks for individual components and behaviors. Unlike traditional unit tests that verify exact outputs, LLM unit tests focus on behavioral constraints and quality criteria that outputs must satisfy.

**Key Principles of LLM Unit Testing:**

1. **Constraint-Based Validation**: Instead of checking for exact matches, tests validate that outputs meet specified constraints (length limits, format requirements, content criteria).

2. **Behavioral Testing**: Tests verify that the model exhibits expected behaviors (following instructions, maintaining consistency, handling edge cases appropriately).

3. **Regression Prevention**: Unit tests catch performance degradation when models, prompts, or configurations change.

**Common Unit Test Categories:**

- **Format Tests**: Ensure outputs match required structures (JSON, markdown, specific templates)
- **Content Tests**: Verify presence of required information and absence of prohibited content  
- **Performance Tests**: Check response times, token usage, and resource consumption
- **Edge Case Tests**: Handle unusual inputs, empty contexts, and boundary conditions

---

## Module 5: Level 2 Evaluation - Human & Model Evaluations

### Slide 5.1: Beyond Automated Metrics
**The Human Element:**
- Subjective quality assessment
- Domain expertise requirements
- Cultural and contextual nuances
- User preference alignment

**Model-as-Judge Approach:**
- LLM-powered evaluation
- Scalable quality assessment  
- Consistent scoring criteria
- Cost-effective alternative to human eval

### Slide 5.2: Human Evaluation Framework
**Evaluation Dimensions:**
1. **Accuracy**: Factual correctness
2. **Relevance**: Answers the question asked
3. **Completeness**: Covers all necessary points
4. **Clarity**: Easy to understand
5. **Helpfulness**: Useful to the user

**Rating Scales:**
- Likert scales (1-5 or 1-7)
- Binary judgments (good/bad)
- Comparative rankings (A vs B)
- Detailed rubrics with criteria

### Slide 5.3: Model-as-Judge Implementation
```python
class LLMJudge:
    def __init__(self, judge_model, criteria):
        self.model = judge_model
        self.criteria = criteria
    
    def evaluate(self, question, answer, reference=None):
        prompt = f"""
        Evaluate this answer based on the criteria:
        Question: {question}
        Answer: {answer}
        Reference: {reference}
        
        Criteria: {self.criteria}
        
        Provide a score from 1-10 and explain your reasoning.
        """
        return self.model.generate(prompt)
```

### Slide 5.4: Alignment Analysis
**Human-Model Agreement:**
- Correlation analysis
- Inter-rater reliability
- Bias identification
- Calibration assessment

**Tracking Metrics:**
- Pearson correlation coefficient
- Cohen's kappa
- Mean absolute error
- Agreement percentage

### Code Example 5.1: Human Evaluation System

```python
import pandas as pd
import numpy as np
from scipy.stats import pearsonr, spearmanr
from sklearn.metrics import cohen_kappa_score
from dataclasses import dataclass
from typing import List, Dict, Optional
import json

@dataclass
class EvaluationCriteria:
    name: str
    description: str
    scale_min: int
    scale_max: int
    scale_labels: Dict[int, str]

@dataclass
class HumanEvaluation:
    evaluator_id: str
    response_id: str
    criteria_scores: Dict[str, int]
    overall_score: int
    comments: Optional[str]
    timestamp: str

class HumanEvaluationSystem:
    def __init__(self):
        self.criteria = self._define_criteria()
        self.evaluations = []
    
    def _define_criteria(self) -> List[EvaluationCriteria]:
        """Define evaluation criteria"""
        return [
            EvaluationCriteria(
                name="accuracy",
                description="Is the response factually correct?",
                scale_min=1,
                scale_max=5,
                scale_labels={
                    1: "Completely inaccurate",
                    2: "Mostly inaccurate", 
                    3: "Partially accurate",
                    4: "Mostly accurate",
                    5: "Completely accurate"
                }
            ),
            EvaluationCriteria(
                name="relevance", 
                description="Does the response address the question?",
                scale_min=1,
                scale_max=5,
                scale_labels={
                    1: "Not relevant",
                    2: "Slightly relevant",
                    3: "Moderately relevant", 
                    4: "Very relevant",
                    5: "Perfectly relevant"
                }
            ),
            EvaluationCriteria(
                name="completeness",
                description="Does the response cover all necessary points?",
                scale_min=1,
                scale_max=5,
                scale_labels={
                    1: "Incomplete",
                    2: "Slightly incomplete",
                    3: "Moderately complete",
                    4: "Very complete", 
                    5: "Perfectly complete"
                }
            ),
            EvaluationCriteria(
                name="clarity",
                description="Is the response clear and well-written?",
                scale_min=1,
                scale_max=5, 
                scale_labels={
                    1: "Very unclear",
                    2: "Unclear",
                    3: "Moderately clear",
                    4: "Clear",
                    5: "Very clear"
                }
            )
        ]
    
    def generate_evaluation_form(self, response_id: str, question: str, response: str) -> str:
        """Generate HTML evaluation form"""
        form_html = f"""
        <div class="evaluation-form">
            <h3>Response Evaluation</h3>
            <p><strong>Question:</strong> {question}</p>
            <p><strong>Response:</strong> {response}</p>
            <form id="eval-{response_id}">
        """
        
        for criteria in self.criteria:
            form_html += f"""
            <div class="criteria-section">
                <h4>{criteria.name.title()}</h4>
                <p>{criteria.description}</p>
                <div class="rating-scale">
            """
            
            for score in range(criteria.scale_min, criteria.scale_max + 1):
                label = criteria.scale_labels.get(score, str(score))
                form_html += f"""
                    <label>
                        <input type="radio" name="{criteria.name}" value="{score}">
                        {score} - {label}
                    </label>
                """
            
            form_html += "</div></div>"
        
        form_html += """
            <div class="overall-section">
                <h4>Overall Quality</h4>
                <div class="rating-scale">
        """
        
        for score in range(1, 6):
            form_html += f"""
                <label>
                    <input type="radio" name="overall" value="{score}">
                    {score}
                </label>
            """
        
        form_html += """
                </div>
            </div>
            <div class="comments-section">
                <label for="comments">Comments (optional):</label>
                <textarea name="comments" rows="4" cols="50"></textarea>
            </div>
            <button type="submit">Submit Evaluation</button>
            </form>
        </div>
        """
        
        return form_html
    
    def record_evaluation(self, evaluation: HumanEvaluation):
        """Record human evaluation"""
        self.evaluations.append(evaluation)
    
    def calculate_inter_rater_reliability(self, response_id: str) -> Dict[str, float]:
        """Calculate inter-rater reliability for a response"""
        response_evals = [e for e in self.evaluations if e.response_id == response_id]
        
        if len(response_evals) < 2:
            return {"error": "Need at least 2 evaluations"}
        
        results = {}
        
        for criteria in self.criteria:
            scores = [e.criteria_scores.get(criteria.name) for e in response_evals]
            scores = [s for s in scores if s is not None]
            
            if len(scores) >= 2:
                # Calculate various reliability metrics
                results[f"{criteria.name}_std"] = np.std(scores)
                results[f"{criteria.name}_range"] = max(scores) - min(scores)
                
                # For categorical data, calculate Cohen's kappa if exactly 2 raters
                if len(scores) == 2:
                    # Convert to binary (high vs low) for kappa calculation
                    binary_scores = [[1 if s >= 4 else 0 for s in scores]]
                    if len(set(binary_scores[0])) > 1:  # Need variation for kappa
                        results[f"{criteria.name}_kappa"] = cohen_kappa_score(
                            [binary_scores[0][0]], [binary_scores[0][1]]
                        )
        
        return results
    
    def generate_evaluation_report(self) -> pd.DataFrame:
        """Generate comprehensive evaluation report"""
        if not self.evaluations:
            return pd.DataFrame()
        
        # Convert evaluations to DataFrame
        eval_data = []
        for eval in self.evaluations:
            row = {
                'evaluator_id': eval.evaluator_id,
                'response_id': eval.response_id,
                'overall_score': eval.overall_score,
                'timestamp': eval.timestamp,
                'comments': eval.comments
            }
            row.update(eval.criteria_scores)
            eval_data.append(row)
        
        df = pd.DataFrame(eval_data)
        
        # Calculate summary statistics
        summary_stats = {}
        for criteria in self.criteria:
            if criteria.name in df.columns:
                summary_stats[f"{criteria.name}_mean"] = df[criteria.name].mean()
                summary_stats[f"{criteria.name}_std"] = df[criteria.name].std()
                summary_stats[f"{criteria.name}_median"] = df[criteria.name].median()
        
        summary_stats['overall_mean'] = df['overall_score'].mean()
        summary_stats['overall_std'] = df['overall_score'].std()
        summary_stats['total_evaluations'] = len(df)
        summary_stats['unique_evaluators'] = df['evaluator_id'].nunique()
        summary_stats['unique_responses'] = df['response_id'].nunique()
        
        return df, summary_stats

class ModelAsJudge:
    def __init__(self, judge_model, evaluation_criteria):
        self.judge_model = judge_model
        self.criteria = evaluation_criteria
    
    def create_evaluation_prompt(self, question: str, response: str, 
                               reference: Optional[str] = None) -> str:
        """Create structured evaluation prompt"""
        
        criteria_text = "\n".join([
            f"- {criteria.name.title()}: {criteria.description} (Scale: {criteria.scale_min}-{criteria.scale_max})"
            for criteria in self.criteria
        ])
        
        prompt = f"""
You are an expert evaluator. Please evaluate the following response based on the specified criteria.

**Question:** {question}

**Response to Evaluate:** {response}
"""
        
        if reference:
            prompt += f"\n**Reference Answer:** {reference}\n"
        
        prompt += f"""
**Evaluation Criteria:**
{criteria_text}

**Instructions:**
1. For each criterion, provide a score and brief explanation
2. Be objective and consistent in your scoring
3. Consider the context and intent of the question
4. Provide constructive feedback

**Format your response as JSON:**
{{
    "scores": {{
        "accuracy": {{"score": X, "explanation": "..."}},
        "relevance": {{"score": X, "explanation": "..."}},
        "completeness": {{"score": X, "explanation": "..."}},
        "clarity": {{"score": X, "explanation": "..."}}
    }},
    "overall_score": X,
    "overall_feedback": "...",
    "strengths": ["strength1", "strength2"],
    "improvements": ["improvement1", "improvement2"]
}}
"""
        
        return prompt
    
    def evaluate(self, question: str, response: str, 
                reference: Optional[str] = None) -> Dict:
        """Evaluate response using LLM judge"""
        prompt = self.create_evaluation_prompt(question, response, reference)
        
        try:
            result = self.judge_model.generate(prompt)
            evaluation = json.loads(result)
            return evaluation
        except json.JSONDecodeError:
            return {"error": "Failed to parse judge evaluation"}
        except Exception as e:
            return {"error": f"Evaluation failed: {str(e)}"}
    
    def batch_evaluate(self, evaluations: List[Dict]) -> List[Dict]:
        """Batch evaluate multiple responses"""
        results = []
        for eval_item in evaluations:
            result = self.evaluate(
                eval_item['question'],
                eval_item['response'], 
                eval_item.get('reference')
            )
            result['id'] = eval_item.get('id')
            results.append(result)
        return results

# Example usage and alignment analysis
def calculate_human_model_alignment(human_evals: List[HumanEvaluation], 
                                   model_evals: List[Dict]) -> Dict[str, float]:
    """Calculate alignment between human and model evaluations"""
    
    # Match evaluations by response_id
    aligned_pairs = []
    for human_eval in human_evals:
        model_eval = next(
            (m for m in model_evals if m.get('id') == human_eval.response_id), 
            None
        )
        if model_eval and 'scores' in model_eval:
            aligned_pairs.append((human_eval, model_eval))
    
    if not aligned_pairs:
        return {"error": "No matching evaluations found"}
    
    alignment_metrics = {}
    
    # Calculate correlation for each criteria
    criteria_names = ['accuracy', 'relevance', 'completeness', 'clarity']
    
    for criteria in criteria_names:
        human_scores = []
        model_scores = []
        
        for human_eval, model_eval in aligned_pairs:
            if criteria in human_eval.criteria_scores and criteria in model_eval['scores']:
                human_scores.append(human_eval.criteria_scores[criteria])
                model_scores.append(model_eval['scores'][criteria]['score'])
        
        if len(human_scores) >= 3:  # Need minimum samples for correlation
            correlation, p_value = pearsonr(human_scores, model_scores)
            alignment_metrics[f"{criteria}_correlation"] = correlation
            alignment_metrics[f"{criteria}_p_value"] = p_value
            
            # Calculate mean absolute error
            mae = np.mean(np.abs(np.array(human_scores) - np.array(model_scores)))
            alignment_metrics[f"{criteria}_mae"] = mae
    
    # Overall score correlation
    human_overall = [h.overall_score for h, m in aligned_pairs]
    model_overall = [m['overall_score'] for h, m in aligned_pairs]
    
    if len(human_overall) >= 3:
        overall_correlation, overall_p = pearsonr(human_overall, model_overall)
        alignment_metrics['overall_correlation'] = overall_correlation
        alignment_metrics['overall_p_value'] = overall_p
        alignment_metrics['overall_mae'] = np.mean(np.abs(
            np.array(human_overall) - np.array(model_overall)
        ))
    
    return alignment_metrics
```

### Written Content 5.1: Human and Model Evaluation Strategies

Level 2 evaluation introduces human judgment and model-based assessment to capture qualitative aspects that automated metrics cannot measure. This approach addresses the fundamental limitation of purely statistical evaluation methods by incorporating semantic understanding and subjective quality assessment.

**Human Evaluation Best Practices:**

Human evaluation provides the gold standard for quality assessment but requires careful design to ensure reliability and scalability. Key considerations include:

1. **Evaluator Training**: Consistent scoring requires clear guidelines and examples. Evaluators need training on criteria definitions, edge cases, and calibration exercises to align their judgments.

2. **Structured Rubrics**: Well-defined scoring criteria with explicit examples help maintain consistency across evaluators and evaluation sessions.

3. **Inter-Rater Reliability**: Multiple evaluators should assess the same outputs to measure agreement levels and identify potential bias or inconsistency issues.

**Model-as-Judge Implementation:**

Using LLMs to evaluate other LLMs offers a scalable alternative to human evaluation while maintaining semantic understanding. This approach works particularly well for:

- **Consistency Checking**: Verifying logical coherence and factual consistency within responses
- **Instruction Following**: Assessing whether outputs comply with specific requirements or constraints  
- **Quality Scoring**: Providing nuanced quality assessments based on multiple criteria

The key to effective model-as-judge systems is careful prompt engineering that provides clear evaluation criteria, examples of different quality levels, and structured output formats that enable automated processing of judgments.

---

## Module 6: Level 3 Evaluation - A/B Testing and Experiments

### Slide 6.1: A/B Testing for LLMs
**Traditional A/B Testing:**
- Binary outcomes (click/no click)
- Large sample sizes
- Statistical significance

**LLM A/B Testing Challenges:**  
- Subjective quality measures
- Variable response lengths
- Context-dependent performance
- User preference heterogeneity

### Slide 6.2: Experimental Design
**Test Setup:**
```
Control Group (A): Current model/prompt
Treatment Group (B): New model/prompt

Random assignment of users/sessions
Consistent evaluation criteria  
Sufficient sample sizes
Controlled variables
```

**Success Metrics:**
- User satisfaction scores
- Task completion rates
- Response quality ratings
- Engagement metrics
- Business KPIs

### Slide 6.3: Statistical Analysis Framework
```python
from scipy import stats
import numpy as np

def analyze_ab_test(control_scores, treatment_scores, alpha=0.05):
    # Perform t-test
    t_stat, p_value = stats.ttest_ind(control_scores, treatment_scores)
    
    # Calculate effect size (Cohen's d)
    pooled_std = np.sqrt(((len(control_scores) - 1) * np.var(control_scores, ddof=1) + 
                         (len(treatment_scores) - 1) * np.var(treatment_scores, ddof=1)) / 
                        (len(control_scores) + len(treatment_scores) - 2))
    
    cohens_d = (np.mean(treatment_scores) - np.mean(control_scores)) / pooled_std
    
    return {
        'p_value': p_value,
        'significant': p_value < alpha,
        'effect_size': cohens_d,
        't_statistic': t_stat
    }
```

### Slide 6.4: Multi-Armed Bandits
**Beyond A/B: Multi-Armed Bandits**
- Dynamic allocation based on performance
- Exploration vs exploitation tradeoff
- Faster convergence to optimal solution
- Reduced opportunity cost

**Implementation:**
```python
class EpsilonGreedyBandit:
    def __init__(self, n_arms, epsilon=0.1):
        self.n_arms = n_arms
        self.epsilon = epsilon
        self.counts = np.zeros(n_arms)
        self.values = np.zeros(n_arms)
    
    def select_arm(self):
        if np.random.random() > self.epsilon:
            return np.argmax(self.values)  # Exploit
        else:
            return np.random.randint(self.n_arms)  # Explore
    
    def update(self, arm, reward):
        self.counts[arm] += 1
        n = self.counts[arm]
        value = self.values[arm]
        self.values[arm] = ((n - 1) / n) * value + (1 / n) * reward
```

### Code Example 6.1: A/B Testing Framework for LLMs

```python
import numpy as np
import pandas as pd
from scipy import stats
from typing import Dict, List, Tuple, Optional
import uuid
from dataclasses import dataclass
from datetime import datetime, timedelta
import json
from enum import Enum

class TestStatus(Enum):
    PLANNING = "planning"
    RUNNING = "running" 
    PAUSED = "paused"
    COMPLETED = "completed"
    FAILED = "failed"

@dataclass
class TestVariant:
    id: str
    name: str
    description: str
    model_config: Dict
    prompt_template: str
    allocation_ratio: float
    is_control: bool = False

@dataclass
class TestMetric:
    name: str
    description: str
    metric_type: str  # 'continuous', 'binary', 'categorical'
    primary: bool = False
    target_improvement: Optional[float] = None

@dataclass 
class UserInteraction:
    user_id: str
    session_id: str
    variant_id: str
    timestamp: datetime
    input_text: str
    output_text: str
    metrics: Dict[str, float]
    feedback: Optional[Dict] = None

class ABTestManager:
    def __init__(self):
        self.active_tests = {}
        self.completed_tests = {}
        self.user_assignments = {}
    
    def create_ab_test(self, 
                      test_name: str,
                      description: str,
                      variants: List[TestVariant],
                      metrics: List[TestMetric],
                      sample_size_per_variant: int,
                      max_duration_days: int = 30,
                      min_effect_size: float = 0.1,
                      significance_level: float = 0.05) -> str:
        """Create new A/B test"""
        
        test_id = str(uuid.uuid4())
        
        # Validate allocation ratios sum to 1.0
        total_allocation = sum(v.allocation_ratio for v in variants)
        if abs(total_allocation - 1.0) > 0.001:
            raise ValueError("Allocation ratios must sum to 1.0")
        
        # Ensure exactly one control variant
        control_variants = [v for v in variants if v.is_control]
        if len(control_variants) != 1:
            raise ValueError("Exactly one variant must be marked as control")
        
        test_config = {
            'id': test_id,
            'name': test_name,
            'description': description,
            'variants': variants,
            'metrics': metrics,
            'sample_size_per_variant': sample_size_per_variant,
            'max_duration_days': max_duration_days,
            'min_effect_size': min_effect_size,
            'significance_level': significance_level,
            'status': TestStatus.PLANNING,
            'start_date': None,
            'end_date': None,
            'interactions': [],
            'results': None
        }
        
        self.active_tests[test_id] = test_config
        return test_id
    
    def start_test(self, test_id: str) -> bool:
        """Start running A/B test"""
        if test_id not in self.active_tests:
            return False
            
        test = self.active_tests[test_id]
        test['status'] = TestStatus.RUNNING
        test['start_date'] = datetime.now()
        test['end_date'] = datetime.now() + timedelta(days=test['max_duration_days'])
        
        return True
    
    def assign_user_to_variant(self, user_id: str, test_id: str) -> str:
        """Assign user to test variant using deterministic hashing"""
        if test_id not in self.active_tests:
            raise ValueError(f"Test {test_id} not found")
        
        test = self.active_tests[test_id]
        if test['status'] != TestStatus.RUNNING:
            raise ValueError(f"Test {test_id} is not running")
        
        # Check if user already assigned
        assignment_key = f"{user_id}_{test_id}"
        if assignment_key in self.user_assignments:
            return self.user_assignments[assignment_key]
        
        # Deterministic assignment based on user_id hash
        hash_value = hash(f"{user_id}_{test_id}") % 10000
        cumulative_ratio = 0.0
        
        for variant in test['variants']:
            cumulative_ratio += variant.allocation_ratio
            if hash_value < cumulative_ratio * 10000:
                self.user_assignments[assignment_key] = variant.id
                return variant.id
        
        # Fallback to control variant
        control_variant = next(v for v in test['variants'] if v.is_control)
        self.user_assignments[assignment_key] = control_variant.id
        return control_variant.id
    
    def record_interaction(self, test_id: str, interaction: UserInteraction):
        """Record user interaction with test variant"""
        if test_id not in self.active_tests:
            raise ValueError(f"Test {test_id} not found")
            
        test = self.active_tests[test_id]
        test['interactions'].append(interaction)
        
        # Check if test should stop (sufficient sample size reached)
        self._check_stopping_criteria(test_id)
    
    def _check_stopping_criteria(self, test_id: str):
        """Check if test should stop based on sample size or significance"""
        test = self.active_tests[test_id]
        interactions_by_variant = {}
        
        for interaction in test['interactions']:
            variant_id = interaction.variant_id
            if variant_id not in interactions_by_variant:
                interactions_by_variant[variant_id] = []
            interactions_by_variant[variant_id].append(interaction)
        
        # Check sample size
        min_sample_size = test['sample_size_per_variant']
        sufficient_sample = all(
            len(interactions_by_variant.get(v.id, [])) >= min_sample_size
            for v in test['variants']
        )
        
        if sufficient_sample:
            # Perform interim analysis
            results = self._analyze_test_results(test_id)
            
            # Check for significance on primary metrics
            primary_metrics = [m for m in test['metrics'] if m.primary]
            significant_results = []
            
            for metric in primary_metrics:
                metric_name = metric.name
                if metric_name in results and 'p_value' in results[metric_name]:
                    if results[metric_name]['p_value'] < test['significance_level']:
                        significant_results.append(metric_name)
            
            # Stop test if primary metrics are significant
            if significant_results:
                self._stop_test(test_id, "Significance threshold reached")
    
    def _stop_test(self, test_id: str, reason: str):
        """Stop test and move to completed tests"""
        test = self.active_tests[test_id]
        test['status'] = TestStatus.COMPLETED
        test['completion_reason'] = reason
        test['completion_date'] = datetime.now()
        
        # Final analysis
        test['results'] = self._analyze_test_results(test_id)
        
        # Move to completed tests
        self.completed_tests[test_id] = test
        del self.active_tests[test_id]
    
    def _analyze_test_results(self, test_id: str) -> Dict:
        """Analyze test results and calculate statistical significance"""
        test = self.active_tests.get(test_id) or self.completed_tests.get(test_id)
        if not test:
            raise ValueError(f"Test {test_id} not found")
        
        # Group interactions by variant
        interactions_by_variant = {}
        for interaction in test['interactions']:
            variant_id = interaction.variant_id
            if variant_id not in interactions_by_variant:
                interactions_by_variant[variant_id] = []
            interactions_by_variant[variant_id].append(interaction)
        
        results = {
            'total_interactions': len(test['interactions']),
            'interactions_by_variant': {
                v_id: len(interactions) 
                for v_id, interactions in interactions_by_variant.items()
            },
            'metrics': {}
        }
        
        # Find control variant
        control_variant = next(v for v in test['variants'] if v.is_control)
        control_interactions = interactions_by_variant.get(control_variant.id, [])
        
        # Analyze each metric
        for metric in test['metrics']:
            metric_name = metric.name
            metric_results = {'metric_type': metric.metric_type}
            
            # Extract metric values by variant
            variant_metrics = {}
            for variant in test['variants']:
                variant_interactions = interactions_by_variant.get(variant.id, [])
                variant_values = [
                    interaction.metrics.get(metric_name) 
                    for interaction in variant_interactions
                    if metric_name in interaction.metrics
                ]
                variant_values = [v for v in variant_values if v is not None]
                variant_metrics[variant.id] = variant_values
            
            # Calculate descriptive statistics
            for variant_id, values in variant_metrics.items():
                if values:
                    variant_name = next(v.name for v in test['variants'] if v.id == variant_id)
                    metric_results[f"{variant_name}_mean"] = np.mean(values)
                    metric_results[f"{variant_name}_std"] = np.std(values)
                    metric_results[f"{variant_name}_count"] = len(values)
            
            # Statistical testing against control
            control_values = variant_metrics.get(control_variant.id, [])
            
            for variant in test['variants']:
                if variant.is_control:
                    continue
                    
                treatment_values = variant_metrics.get(variant.id, [])
                
                if len(control_values) >= 10 and len(treatment_values) >= 10:
                    # Perform appropriate statistical test
                    if metric.metric_type == 'continuous':
                        # T-test for continuous metrics
                        t_stat, p_value = stats.ttest_ind(control_values, treatment_values)
                        
                        # Calculate effect size (Cohen's d)
                        pooled_std = np.sqrt(
                            ((len(control_values) - 1) * np.var(control_values, ddof=1) + 
                             (len(treatment_values) - 1) * np.var(treatment_values, ddof=1)) / 
                            (len(control_values) + len(treatment_values) - 2)
                        )
                        
                        if pooled_std > 0:
                            cohens_d = (np.mean(treatment_values) - np.mean(control_values)) / pooled_std
                        else:
                            cohens_d = 0
                        
                        metric_results[f"{variant.name}_vs_control"] = {
                            'p_value': p_value,
                            'significant': p_value < test['significance_level'],
                            'effect_size': cohens_d,
                            't_statistic': t_stat,
                            'control_mean': np.mean(control_values),
                            'treatment_mean': np.mean(treatment_values),
                            'improvement': ((np.mean(treatment_values) - np.mean(control_values)) / 
                                          np.mean(control_values) * 100) if np.mean(control_values) != 0 else 0
                        }
                    
                    elif metric.metric_type == 'binary':
                        # Chi-square test for binary metrics
                        control_successes = sum(control_values)
                        control_trials = len(control_values)
                        treatment_successes = sum(treatment_values)
                        treatment_trials = len(treatment_values)
                        
                        # Create contingency table
                        contingency_table = np.array([
                            [control_successes, control_trials - control_successes],
                            [treatment_successes, treatment_trials - treatment_successes]
                        ])
                        
                        chi2, p_value, _, _ = stats.chi2_contingency(contingency_table)
                        
                        control_rate = control_successes / control_trials
                        treatment_rate = treatment_successes / treatment_trials
                        
                        metric_results[f"{variant.name}_vs_control"] = {
                            'p_value': p_value,
                            'significant': p_value < test['significance_level'],
                            'chi2_statistic': chi2,
                            'control_rate': control_rate,
                            'treatment_rate': treatment_rate,
                            'lift': ((treatment_rate - control_rate) / control_rate * 100) 
                                   if control_rate > 0 else 0
                        }
            
            results['metrics'][metric_name] = metric_results
        
        return results
    
    def get_test_status(self, test_id: str) -> Dict:
        """Get current test status and interim results"""
        test = self.active_tests.get(test_id) or self.completed_tests.get(test_id)
        if not test:
            raise ValueError(f"Test {test_id} not found")
        
        status_info = {
            'test_id': test_id,
            'name': test['name'],
            'status': test['status'].value,
            'start_date': test['start_date'],
            'total_interactions': len(test['interactions'])
        }
        
        if test['status'] in [TestStatus.RUNNING, TestStatus.COMPLETED]:
            status_info['results'] = self._analyze_test_results(test_id)
        
        return status_info

# Example usage
def create_example_test():
    """Example of creating and running an A/B test"""
    
    # Initialize test manager
    ab_manager = ABTestManager()
    
    # Define test variants
    variants = [
        TestVariant(
            id="control_v1",
            name="Control",
            description="Current production prompt",
            model_config={"temperature": 0.7, "model": "gpt-4"},
            prompt_template="Answer the following question: {question}",
            allocation_ratio=0.5,
            is_control=True
        ),
        TestVariant(
            id="treatment_v1", 
            name="Enhanced Prompt",
            description="Improved prompt with context",
            model_config={"temperature": 0.7, "model": "gpt-4"},
            prompt_template="You are a helpful assistant. Please provide a comprehensive answer to: {question}",
            allocation_ratio=0.5,
            is_control=False
        )
    ]
    
    # Define metrics
    metrics = [
        TestMetric(
            name="user_satisfaction",
            description="User satisfaction rating (1-5)",
            metric_type="continuous",
            primary=True,
            target_improvement=0.2
        ),
        TestMetric(
            name="task_completion", 
            description="Did user complete the task?",
            metric_type="binary",
            primary=False
        ),
        TestMetric(
            name="response_length",
            description="Number of words in response",
            metric_type="continuous", 
            primary=False
        )
    ]
    
    # Create test
    test_id = ab_manager.create_ab_test(
        test_name="Prompt Enhancement Test",
        description="Testing improved prompt template for better user satisfaction",
        variants=variants,
        metrics=metrics,
        sample_size_per_variant=1000,
        max_duration_days=14,
        min_effect_size=0.1
    )
    
    return ab_manager, test_id
```

### Written Content 6.1: Advanced Experimentation for LLM Systems

Level 3 evaluation introduces rigorous experimental methodologies to test LLM systems under real-world conditions. A/B testing and controlled experiments provide the highest confidence in performance improvements by measuring actual user behavior rather than proxy metrics.

**Challenges in LLM A/B Testing:**

LLM applications present unique challenges for traditional A/B testing methodologies:

1. **Variable Output Quality**: Unlike web interfaces with clear success metrics (clicks, conversions), LLM outputs require subjective quality assessment that can vary between users.

2. **Context Dependency**: The same prompt might perform differently depending on user intent, domain expertise, or conversation history, making it difficult to isolate treatment effects.

3. **Long-term Effects**: LLM interactions often have delayed impact on user satisfaction or task completion, requiring longer observation periods than typical web experiments.

**Multi-Armed Bandit Approaches:**

For scenarios where traditional A/B testing is too slow or costly, multi-armed bandit algorithms offer dynamic allocation strategies that maximize performance while gathering experimental data. These approaches are particularly valuable for:

- **Prompt Optimization**: Continuously testing multiple prompt variations and allocating more traffic to better-performing variants
- **Model Selection**: Dynamically choosing between different models based on real-time performance feedback
- **Parameter Tuning**: Optimizing temperature, top-p, and other generation parameters based on user engagement

**Best Practices for LLM Experimentation:**

1. **Clear Success Metrics**: Define measurable outcomes that correlate with business objectives (user satisfaction, task completion, retention)
2. **Sufficient Sample Sizes**: Account for higher variance in subjective quality metrics when calculating required sample sizes
3. **Randomization Strategies**: Use deterministic user hashing to ensure consistent experiences while maintaining randomization
4. **Statistical Rigor**: Apply appropriate statistical tests for the metric types being measured (continuous, binary, ordinal)

---

## Module 7: Essential Evaluation Metrics

### Slide 7.1: Metric Categories
**Reference-Based Metrics:**
- BLEU: Precision-focused, n-gram overlap
- ROUGE: Recall-focused, good for summarization  
- METEOR: Considers synonyms and paraphrasing
- BERTScore: Semantic similarity using embeddings

**Reference-Free Metrics:**
- Perplexity: Language model confidence
- Coherence: Logical flow and consistency
- Fluency: Grammar and readability
- Diversity: Vocabulary richness and repetition

### Slide 7.2: BLEU Score Implementation
```python
from nltk.translate.bleu_score import sentence_bleu, corpus_bleu
from nltk.tokenize import word_tokenize

def calculate_bleu(reference, candidate):
    """Calculate BLEU score for single sentence"""
    reference_tokens = word_tokenize(reference.lower())
    candidate_tokens = word_tokenize(candidate.lower())
    
    # BLEU with different n-gram weights
    weights = [(1, 0, 0, 0),    # BLEU-1
               (0.5, 0.5, 0, 0), # BLEU-2  
               (0.33, 0.33, 0.33, 0), # BLEU-3
               (0.25, 0.25, 0.25, 0.25)] # BLEU-4
    
    scores = []
    for weight in weights:
        score = sentence_bleu([reference_tokens], candidate_tokens, weights=weight)
        scores.append(score)
    
    return {
        'bleu_1': scores[0],
        'bleu_2': scores[1], 
        'bleu_3': scores[2],
        'bleu_4': scores[3]
    }
```

### Slide 7.3: Semantic Similarity Metrics
```python
from sentence_transformers import SentenceTransformer
from sklearn.metrics.pairwise import cosine_similarity
import numpy as np

class SemanticEvaluator:
    def __init__(self):
        self.model = SentenceTransformer('all-MiniLM-L6-v2')
    
    def bert_score(self, reference, candidate):
        """Calculate BERTScore using sentence embeddings"""
        ref_embedding = self.model.encode([reference])
        cand_embedding = self.model.encode([candidate])
        
        similarity = cosine_similarity(ref_embedding, cand_embedding)[0][0]
        return similarity
    
    def semantic_similarity(self, text1, text2):
        """General semantic similarity score"""
        embeddings = self.model.encode([text1, text2])
        return cosine_similarity([embeddings[0]], [embeddings[1]])[0][0]
```

### Slide 7.4: Task-Specific Metrics
**Question Answering:**
- Exact Match (EM)
- F1 Score
- Answer Similarity

**Summarization:**
- ROUGE-L (Longest Common Subsequence)
- Content Overlap
- Factual Consistency

**Code Generation:**  
- Compilation Success Rate
- Test Pass Rate
- Functional Correctness

**Dialogue Systems:**
- Response Relevance
- Conversation Flow
- User Satisfaction

### Code Example 7.1: Comprehensive Evaluation Metrics Suite

```python
import numpy as np
import pandas as pd
from typing import List, Dict, Any, Optional, Tuple
from dataclasses import dataclass
from abc import ABC, abstractmethod
import re
import json
import math
from collections import Counter
from sentence_transformers import SentenceTransformer
from sklearn.metrics.pairwise import cosine_similarity
from nltk.translate.bleu_score import sentence_bleu, corpus_bleu
from nltk.tokenize import word_tokenize, sent_tokenize
import nltk
from rouge_score import rouge_scorer

# Download required NLTK data
try:
    nltk.data.find('tokenizers/punkt')
except LookupError:
    nltk.download('punkt')

@dataclass
class EvaluationResult:
    metric_name: str
    score: float
    details: Optional[Dict[str, Any]] = None
    error: Optional[str] = None

class BaseMetric(ABC):
    """Base class for evaluation metrics"""
    
    @abstractmethod
    def compute(self, reference: str, candidate: str, **kwargs) -> EvaluationResult:
        pass
    
    @abstractmethod
    def get_name(self) -> str:
        pass

class BLEUMetric(BaseMetric):
    """BLEU score implementation"""
    
    def __init__(self, n_grams: List[int] = [1, 2, 3, 4]):
        self.n_grams = n_grams
    
    def compute(self, reference: str, candidate: str, **kwargs) -> EvaluationResult:
        try:
            # Tokenize
            reference_tokens = word_tokenize(reference.lower())
            candidate_tokens = word_tokenize(candidate.lower())
            
            scores = {}
            
            for n in self.n_grams:
                # Create weights for n-gram
                weights = [1/n if i < n else 0 for i in range(4)]
                
                score = sentence_bleu(
                    [reference_tokens], 
                    candidate_tokens, 
                    weights=weights
                )
                scores[f'bleu_{n}'] = score
            
            # Calculate overall BLEU-4
            weights = [0.25, 0.25, 0.25, 0.25]
            bleu_4 = sentence_bleu([reference_tokens], candidate_tokens, weights=weights)
            
            return EvaluationResult(
                metric_name=self.get_name(),
                score=bleu_4,
                details=scores
            )
            
        except Exception as e:
            return EvaluationResult(
                metric_name=self.get_name(),
                score=0.0,
                error=str(e)
            )
    
    def get_name(self) -> str:
        return "BLEU"

class ROUGEMetric(BaseMetric):
    """ROUGE score implementation"""
    
    def __init__(self, rouge_types: List[str] = ['rouge1', 'rouge2', 'rougeL']):
        self.rouge_types = rouge_types
        self.scorer = rouge_scorer.RougeScorer(rouge_types, use_stemmer=True)
    
    def compute(self, reference: str, candidate: str, **kwargs) -> EvaluationResult:
        try:
            scores = self.scorer.score(reference, candidate)
            
            rouge_scores = {}
            for rouge_type in self.rouge_types:
                rouge_scores[f'{rouge_type}_precision'] = scores[rouge_type].precision
                rouge_scores[f'{rouge_type}_recall'] = scores[rouge_type].recall
                rouge_scores[f'{rouge_type}_fmeasure'] = scores[rouge_type].fmeasure
            
            # Use ROUGE-L F-measure as primary score
            primary_score = scores['rougeL'].fmeasure if 'rougeL' in scores else 0.0
            
            return EvaluationResult(
                metric_name=self.get_name(),
                score=primary_score,
                details=rouge_scores
            )
            
        except Exception as e:
            return EvaluationResult(
                metric_name=self.get_name(),
                score=0.0,
                error=str(e)
            )
    
    def get_name(self) -> str:
        return "ROUGE"

class BERTScoreMetric(BaseMetric):
    """BERTScore using sentence transformers"""
    
    def __init__(self, model_name: str = 'all-MiniLM-L6-v2'):
        self.model = SentenceTransformer(model_name)
    
    def compute(self, reference: str, candidate: str, **kwargs) -> EvaluationResult:
        try:
            # Get embeddings
            ref_embedding = self.model.encode([reference])
            cand_embedding = self.model.encode([candidate])
            
            # Calculate cosine similarity
            similarity = cosine_similarity(ref_embedding, cand_embedding)[0][0]
            
            return EvaluationResult(
                metric_name=self.get_name(),
                score=float(similarity),
                details={'cosine_similarity': float(similarity)}
            )
            
        except Exception as e:
            return EvaluationResult(
                metric_name=self.get_name(),
                score=0.0,
                error=str(e)
            )
    
    def get_name(self) -> str:
        return "BERTScore"

class ExactMatchMetric(BaseMetric):
    """Exact match for factual accuracy"""
    
    def __init__(self, case_sensitive: bool = False, strip_whitespace: bool = True):
        self.case_sensitive = case_sensitive
        self.strip_whitespace = strip_whitespace
    
    def compute(self, reference: str, candidate: str, **kwargs) -> EvaluationResult:
        try:
            ref = reference
            cand = candidate
            
            if self.strip_whitespace:
                ref = ref.strip()
                cand = cand.strip()
            
            if not self.case_sensitive:
                ref = ref.lower()
                cand = cand.lower()
            
            match = int(ref == cand)
            
            return EvaluationResult(
                metric_name=self.get_name(),
                score=float(match),
                details={
                    'exact_match': match,
                    'reference_length': len(reference),
                    'candidate_length': len(candidate)
                }
            )
            
        except Exception as e:
            return EvaluationResult(
                metric_name=self.get_name(), 
                score=0.0,
                error=str(e)
            )
    
    def get_name(self) -> str:
        return "ExactMatch"

class F1ScoreMetric(BaseMetric):
    """F1 score for token overlap"""
    
    def compute(self, reference: str, candidate: str, **kwargs) -> EvaluationResult:
        try:
            ref_tokens = set(word_tokenize(reference.lower()))
            cand_tokens = set(word_tokenize(candidate.lower()))
            
            if len(cand_tokens) == 0:
                return EvaluationResult(
                    metric_name=self.get_name(),
                    score=0.0,
                    details={'precision': 0.0, 'recall': 0.0, 'f1': 0.0}
                )
            
            intersection = ref_tokens.intersection(cand_tokens)
            
            precision = len(intersection) / len(cand_tokens)
            recall = len(intersection) / len(ref_tokens) if len(ref_tokens) > 0 else 0.0
            
            f1 = 2 * (precision * recall) / (precision + recall) if (precision + recall) > 0 else 0.0
            
            return EvaluationResult(
                metric_name=self.get_name(),
                score=f1,
                details={
                    'precision': precision,
                    'recall': recall,
                    'f1': f1,
                    'common_tokens': len(intersection),
                    'ref_tokens': len(ref_tokens),
                    'cand_tokens': len(cand_tokens)
                }
            )
            
        except Exception as e:
            return EvaluationResult(
                metric_name=self.get_name(),
                score=0.0,
                error=str(e)
            )
    
    def get_name(self) -> str:
        return "F1Score"

class FluentlyMetric(BaseMetric):
    """Fluency assessment based on language modeling"""
    
    def __init__(self):
        # This would typically use a language model for perplexity calculation
        # For simplicity, we'll use heuristics
        pass
    
    def compute(self, reference: str, candidate: str, **kwargs) -> EvaluationResult:
        try:
            # Simple fluency heuristics
            score = self._calculate_fluency_heuristic(candidate)
            
            return EvaluationResult(
                metric_name=self.get_name(),
                score=score,
                details={'fluency_score': score}
            )
            
        except Exception as e:
            return EvaluationResult(
                metric_name=self.get_name(),
                score=0.0,
                error=str(e)
            )
    
    def _calculate_fluency_heuristic(self, text: str) -> float:
        """Simple fluency heuristic based on text characteristics"""
        sentences = sent_tokenize(text)
        if not sentences:
            return 0.0
        
        # Calculate average sentence length
        avg_sentence_length = sum(len(word_tokenize(s)) for s in sentences) / len(sentences)
        
        # Penalize very short or very long sentences
        length_score = min(1.0, avg_sentence_length / 15.0) if avg_sentence_length < 15 else max(0.2, 1.0 - (avg_sentence_length - 15) / 50.0)
        
        # Check for basic punctuation
        punct_score = 1.0 if any(p in text for p in '.!?') else 0.5
        
        # Check for capitalization
        cap_score = 1.0 if any(c.isupper() for c in text) else 0.7
        
        return (length_score + punct_score + cap_score) / 3.0
    
    def get_name(self) -> str:
        return "Fluency"

class CoherenceMetric(BaseMetric):
    """Coherence assessment using semantic similarity between sentences"""
    
    def __init__(self, model_name: str = 'all-MiniLM-L6-v2'):
        self.model = SentenceTransformer(model_name)
    
    def compute(self, reference: str, candidate: str, **kwargs) -> EvaluationResult:
        try:
            sentences = sent_tokenize(candidate)
            
            if len(sentences) <= 1:
                return EvaluationResult(
                    metric_name=self.get_name(),
                    score=1.0,  # Single sentence is perfectly coherent
                    details={'num_sentences': len(sentences)}
                )
            
            # Calculate embeddings for all sentences
            embeddings = self.model.encode(sentences)
            
            # Calculate average pairwise similarity
            similarities = []
            for i in range(len(sentences) - 1):
                similarity = cosine_similarity(
                    [embeddings[i]], [embeddings[i + 1]]
                )[0][0]
                similarities.append(similarity)
            
            avg_coherence = np.mean(similarities)
            
            return EvaluationResult(
                metric_name=self.get_name(),
                score=float(avg_coherence),
                details={
                    'average_coherence': float(avg_coherence),
                    'num_sentences': len(sentences),
                    'pairwise_similarities': [float(s) for s in similarities]
                }
            )
            
        except Exception as e:
            return EvaluationResult(
                metric_name=self.get_name(),
                score=0.0,
                error=str(e)
            )
    
    def get_name(self) -> str:
        return "Coherence"

class LengthMetric(BaseMetric):
    """Response length metrics"""
    
    def compute(self, reference: str, candidate: str, **kwargs) -> EvaluationResult:
        try:
            ref_words = len(word_tokenize(reference))
            cand_words = len(word_tokenize(candidate))
            
            # Length ratio
            length_ratio = cand_words / ref_words if ref_words > 0 else 0.0
            
            # Penalty for extreme length differences
            length_score = 1.0 - abs(1.0 - length_ratio) if length_ratio <= 2.0 else 0.0
            
            return EvaluationResult(
                metric_name=self.get_name(),
                score=length_score,
                details={
                    'reference_words': ref_words,
                    'candidate_words': cand_words,
                    'length_ratio': length_ratio,
                    'length_score': length_score
                }
            )
            
        except Exception as e:
            return EvaluationResult(
                metric_name=self.get_name(),
                score=0.0,
                error=str(e)
            )
    
    def get_name(self) -> str:
        return "Length"

class CompositeEvaluator:
    """Combines multiple metrics for comprehensive evaluation"""
    
    def __init__(self, metrics: List[BaseMetric], weights: Optional[Dict[str, float]] = None):
        self.metrics = metrics
        self.weights = weights or {metric.get_name(): 1.0 for metric in metrics}
    
    def evaluate(self, reference: str, candidate: str, **kwargs) -> Dict[str, EvaluationResult]:
        """Evaluate using all metrics"""
        results = {}
        
        for metric in self.metrics:
            result = metric.compute(reference, candidate, **kwargs)
            results[metric.get_name()] = result
        
        # Calculate weighted average
        if len(results) > 0:
            valid_scores = []
            valid_weights = []
            
            for metric_name, result in results.items():
                if result.error is None:
                    valid_scores.append(result.score)
                    valid_weights.append(self.weights.get(metric_name, 1.0))
            
            if valid_scores:
                weighted_score = np.average(valid_scores, weights=valid_weights)
                results['Composite'] = EvaluationResult(
                    metric_name='Composite',
                    score=float(weighted_score),
                    details={
                        'individual_scores': {name: res.score for name, res in results.items() if res.error is None},
                        'weights': self.weights
                    }
                )
        
        return results
    
    def evaluate_batch(self, reference_candidate_pairs: List[Tuple[str, str]], **kwargs) -> pd.DataFrame:
        """Evaluate multiple pairs and return DataFrame"""
        all_results = []
        
        for i, (reference, candidate) in enumerate(reference_candidate_pairs):
            results = self.evaluate(reference, candidate, **kwargs)
            
            row = {'pair_id': i, 'reference': reference, 'candidate': candidate}
            for metric_name, result in results.items():
                row[f'{metric_name}_score'] = result.score
                row[f'{metric_name}_error'] = result.error
            
            all_results.append(row)
        
        return pd.DataFrame(all_results)

# Example usage
def create_comprehensive_evaluator() -> CompositeEvaluator:
    """Create evaluator with standard metrics"""
    metrics = [
        BLEUMetric(),
        ROUGEMetric(),
        BERTScoreMetric(),
        ExactMatchMetric(),
        F1ScoreMetric(),
        FluentlyMetric(),
        CoherenceMetric(),
        LengthMetric()
    ]
    
    # Define weights based on importance
    weights = {
        'BLEU': 0.15,
        'ROUGE': 0.15,
        'BERTScore': 0.20,
        'ExactMatch': 0.10,
        'F1Score': 0.15,
        'Fluency': 0.10,
        'Coherence': 0.10,
        'Length': 0.05
    }
    
    return CompositeEvaluator(metrics, weights)

# Example test cases
if __name__ == "__main__":
    evaluator = create_comprehensive_evaluator()
    
    # Test cases
    test_cases = [
        (
            "The capital of France is Paris.",
            "Paris is the capital of France."
        ),
        (
            "Machine learning is a subset of artificial intelligence that focuses on algorithms.",
            "ML is part of AI and deals with algorithms."
        ),
        (
            "Write a detailed explanation of photosynthesis in plants.",
            "Photosynthesis is the process by which plants convert light energy into chemical energy."
        )
    ]
    
    # Evaluate
    results_df = evaluator.evaluate_batch(test_cases)
    print(results_df[['pair_id', 'Composite_score', 'BERTScore_score', 'ROUGE_score', 'Fluency_score']])
```

### Written Content 7.1: Selecting and Implementing Evaluation Metrics

Effective LLM evaluation requires a carefully curated set of metrics that capture different aspects of output quality. No single metric can fully represent the multidimensional nature of language generation quality, making it essential to use complementary metrics that provide comprehensive coverage.

**Reference-Based vs. Reference-Free Metrics:**

Reference-based metrics compare generated outputs against gold standard references, providing objective quality measures for tasks with clear correct answers. These work well for translation, summarization, and factual question answering where reference answers exist.

Reference-free metrics assess output quality without ground truth references, making them suitable for creative tasks, open-ended generation, and scenarios where multiple valid outputs exist. These metrics focus on intrinsic qualities like fluency, coherence, and informativeness.

**Task-Specific Considerations:**

Different applications require tailored metric selections:

- **Customer Support**: Prioritize relevance, helpfulness, and politeness metrics
- **Content Generation**: Focus on creativity, engagement, and brand alignment
- **Code Generation**: Emphasize correctness, efficiency, and maintainability
- **Educational Applications**: Balance accuracy with pedagogical effectiveness

**Metric Reliability and Validity:**

When selecting metrics, consider their correlation with human judgment and business outcomes. Metrics should be:
- **Reliable**: Consistent across multiple evaluations of the same output
- **Valid**: Actually measuring the quality dimension they claim to measure  
- **Actionable**: Providing insights that can guide improvement efforts
- **Scalable**: Computationally efficient for large-scale evaluation

---

## Module 8: Common Pitfalls and Best Practices

### Slide 8.1: Top 10 Evaluation Pitfalls
1. **Over-relying on a single metric**
2. **Ignoring edge cases and failure modes** 
3. **Insufficient sample sizes for statistical significance**
4. **Cherry-picking favorable results**
5. **Not accounting for metric limitations**
6. **Forgetting about computational costs**
7. **Misaligning metrics with business objectives**
8. **Inadequate baseline comparisons**
9. **Ignoring user feedback and preferences**
10. **Poor documentation and reproducibility**

### Slide 8.2: Best Practices Framework
**Before Evaluation:**
✅ Define clear success criteria
✅ Establish baseline performance
✅ Select appropriate metrics
✅ Plan for statistical significance
✅ Document methodology

**During Evaluation:**
✅ Use multiple complementary metrics
✅ Test on diverse datasets
✅ Monitor for bias and fairness
✅ Collect qualitative feedback
✅ Track resource utilization

**After Evaluation:**
✅ Validate results with stakeholders
✅ Plan improvement iterations
✅ Document lessons learned
✅ Share findings with team
✅ Update evaluation processes

### Slide 8.3: Metric Selection Decision Tree
```
Start: What type of task?
├── Factual QA → Use EM, F1, BERTScore
├── Summarization → Use ROUGE, Factuality, Length
├── Translation → Use BLEU, METEOR, human eval
├── Creative Writing → Use Diversity, Fluency, Human eval
├── Code Generation → Use Pass@k, Compilation rate
└── Dialog → Use Relevance, Engagement, Safety
```

### Written Content 8.1: Avoiding Common Evaluation Pitfalls

Even well-intentioned evaluation efforts can lead to misleading conclusions if common pitfalls are not carefully avoided. Understanding these failure modes is crucial for building reliable evaluation systems that actually drive improvement.

**The Single Metric Trap:** Perhaps the most common mistake is over-relying on a single evaluation metric. BLEU scores dominated machine translation evaluation for years, leading to systems optimized for n-gram overlap rather than actual translation quality. Modern LLM evaluation requires multiple metrics that capture different quality dimensions.

**Sample Size and Statistical Power:** Many teams rush to conclusions based on small sample sizes that lack statistical power. A model that performs better on 50 test cases may not actually be superior - the difference could be due to random variation. Proper power analysis and significance testing are essential for reliable conclusions.

**The Cherry-Picking Problem:** It's natural to focus on examples where your system performs well, but this can lead to overconfidence in model capabilities. Systematic evaluation must include challenging cases, edge conditions, and failure modes to provide an honest assessment of system performance.

**Misalignment with Business Objectives:** Technical metrics may not correlate with what actually matters to users or business outcomes. A chatbot might score well on response fluency while failing to resolve customer issues effectively. Regular validation against real-world performance indicators is essential.

**Evaluation Best Practices:**

1. **Metric Triangulation**: Use multiple complementary metrics to build confidence in conclusions
2. **Adversarial Testing**: Actively seek out failure cases and edge conditions  
3. **User-Centered Validation**: Regularly validate technical metrics against user satisfaction and business outcomes
4. **Longitudinal Tracking**: Monitor performance over time to catch degradation or drift
5. **Transparent Reporting**: Document methodology, limitations, and uncertainty in all evaluation reports

---

## Module 9: Practical Implementation Guide

### Slide 9.1: Evaluation Pipeline Architecture
```
┌─────────────┐    ┌─────────────┐    ┌─────────────┐
│   INPUT     │───▶│ GENERATION  │───▶│ EVALUATION  │
│ Test Cases  │    │   Model     │    │  Pipeline   │
└─────────────┘    └─────────────┘    └─────────────┘
                                            │
┌─────────────┐    ┌─────────────┐         │
│  REPORTING  │◀───│   STORAGE   │◀────────┘
│ Dashboard   │    │  Database   │
└─────────────┘    └─────────────┘
```

### Slide 9.2: Technology Stack
**Core Components:**
- **Testing Framework**: pytest + custom LLM extensions
- **Metrics Library**: deepeval, langsmith, custom implementations
- **Data Storage**: PostgreSQL for results, S3 for artifacts
- **Orchestration**: Apache Airflow for automation
- **Monitoring**: Grafana + Prometheus for dashboards
- **CI/CD Integration**: GitHub Actions for automated testing

### Slide 9.3: Implementation Checklist
**Phase 1: Foundation (Week 1-2)**
□ Set up testing infrastructure
□ Implement basic unit tests  
□ Create evaluation data pipeline
□ Establish baseline metrics

**Phase 2: Scaling (Week 3-4)**
□ Add human evaluation workflows
□ Implement A/B testing framework
□ Create automated reporting
□ Set up continuous monitoring

**Phase 3: Optimization (Week 5-6)**
□ Fine-tune metric weights
□ Optimize evaluation performance
□ Add advanced analytics
□ Document processes and handoff

### Code Example 9.1: Complete Evaluation Pipeline

```python
import asyncio
import logging
from typing import Dict, List, Any, Optional
from dataclasses import dataclass, asdict
from datetime import datetime, timedelta
import json
import pandas as pd
import sqlalchemy as sa
from sqlalchemy import create_engine, Table, Column, Integer, String, Float, DateTime, Text, Boolean
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker
import boto3
from pathlib import Path
import yaml

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

Base = declarative_base()

class EvaluationRun(Base):
    """Database model for evaluation runs"""
    __tablename__ = 'evaluation_runs'
    
    id = Column(Integer, primary_key=True)
    run_id = Column(String(50), unique=True, nullable=False)
    model_name = Column(String(100), nullable=False)
    model_version = Column(String(50), nullable=False)
    test_suite = Column(String(100), nullable=False)
    start_time = Column(DateTime, nullable=False)
    end_time = Column(DateTime)
    status = Column(String(20), nullable=False)  # running, completed, failed
    total_test_cases = Column(Integer)
    passed_test_cases = Column(Integer)
    failed_test_cases = Column(Integer)
    average_score = Column(Float)
    config = Column(Text)  # JSON string
    error_message = Column(Text)

class TestResult(Base):
    """Database model for individual test results"""
    __tablename__ = 'test_results'
    
    id = Column(Integer, primary_key=True)
    run_id = Column(String(50), nullable=False)
    test_case_id = Column(String(100), nullable=False)
    test_name = Column(String(200), nullable=False)
    category = Column(String(50))
    input_text = Column(Text)
    expected_output = Column(Text)
    actual_output = Column(Text)
    passed = Column(Boolean, nullable=False)
    execution_time = Column(Float)  # seconds
    timestamp = Column(DateTime, nullable=False)
    
class MetricResult(Base):
    """Database model for metric scores"""
    __tablename__ = 'metric_results'
    
    id = Column(Integer, primary_key=True)
    test_result_id = Column(Integer, nullable=False)
    metric_name = Column(String(100), nullable=False)
    score = Column(Float, nullable=False)
    details = Column(Text)  # JSON string

@dataclass
class EvaluationConfig:
    """Configuration for evaluation pipeline"""
    model_name: str
    model_version: str
    test_suite_path: str
    metrics: List[str]
    database_url: str
    s3_bucket: Optional[str] = None
    batch_size: int = 10
    max_parallel: int = 5
    timeout_seconds: int = 30
    save_artifacts: bool = True

class EvaluationPipeline:
    """Complete evaluation pipeline implementation"""
    
    def __init__(self, config: EvaluationConfig):
        self.config = config
        self.engine = create_engine(config.database_url)
        Base.metadata.create_all(self.engine)
        self.Session = sessionmaker(bind=self.engine)
        
        # Initialize S3 client if configured
        self.s3_client = boto3.client('s3') if config.s3_bucket else None
        
        # Initialize evaluators
        self.evaluators = self._initialize_evaluators()
    
    def _initialize_evaluators(self) -> Dict[str, Any]:
        """Initialize metric evaluators based on config"""
        from evaluation_metrics import (
            BLEUMetric, ROUGEMetric, BERTScoreMetric, 
            ExactMatchMetric, F1ScoreMetric, FluentlyMetric
        )
        
        evaluator_map = {
            'bleu': BLEUMetric(),
            'rouge': ROUGEMetric(),
            'bertscore': BERTScoreMetric(),
            'exact_match': ExactMatchMetric(),
            'f1_score': F1ScoreMetric(),
            'fluency': FluentlyMetric()
        }
        
        return {name: evaluator_map[name] for name in self.config.metrics if name in evaluator_map}
    
    def load_test_suite(self, test_suite_path: str) -> List[Dict[str, Any]]:
        """Load test cases from file"""
        path = Path(test_suite_path)
        
        if path.suffix == '.json':
            with open(path, 'r') as f:
                data = json.load(f)
        elif path.suffix in ['.yml', '.yaml']:
            with open(path, 'r') as f:
                data = yaml.safe_load(f)
        else:
            raise ValueError(f"Unsupported file format: {path.suffix}")
        
        return data.get('test_cases', [])
    
    async def run_single_test(self, test_case: Dict[str, Any], model) -> Dict[str, Any]:
        """Execute single test case"""
        start_time = datetime.now()
        
        try:
            # Generate model output
            output = await asyncio.wait_for(
                model.generate_async(test_case['input']),
                timeout=self.config.timeout_seconds
            )
            
            # Run evaluations
            evaluation_results = {}
            for metric_name, evaluator in self.evaluators.items():
                try:
                    result = evaluator.compute(
                        reference=test_case.get('expected_output', ''),
                        candidate=output
                    )
                    evaluation_results[metric_name] = result
                except Exception as e:
                    logger.error(f"Error in {metric_name} evaluation: {e}")
                    evaluation_results[metric_name] = {
                        'score': 0.0,
                        'error': str(e)
                    }
            
            # Determine if test passed
            passed = self._determine_test_pass(test_case, evaluation_results)
            
            execution_time = (datetime.now() - start_time).total_seconds()
            
            return {
                'test_case_id': test_case.get('id', 'unknown'),
                'test_name': test_case.get('name', 'unnamed'),
                'category': test_case.get('category', 'general'),
                'input': test_case['input'],
                'expected_output': test_case.get('expected_output', ''),
                'actual_output': output,
                'passed': passed,
                'execution_time': execution_time,
                'evaluation_results': evaluation_results,
                'timestamp': datetime.now()
            }
            
        except asyncio.TimeoutError:
            return {
                'test_case_id': test_case.get('id', 'unknown'),
                'test_name': test_case.get('name', 'unnamed'),
                'category': test_case.get('category', 'general'),
                'input': test_case['input'],
                'expected_output': test_case.get('expected_output', ''),
                'actual_output': '',
                'passed': False,
                'execution_time': self.config.timeout_seconds,
                'evaluation_results': {'error': 'Timeout'},
                'timestamp': datetime.now(),
                'error': 'Timeout'
            }
        except Exception as e:
            return {
                'test_case_id': test_case.get('id', 'unknown'),
                'test_name': test_case.get('name', 'unnamed'),
                'category': test_case.get('category', 'general'),
                'input': test_case['input'],
                'expected_output': test_case.get('expected_output', ''),
                'actual_output': '',
                'passed': False,
                'execution_time': (datetime.now() - start_time).total_seconds(),
                'evaluation_results': {'error': str(e)},
                'timestamp': datetime.now(),
                'error': str(e)
            }
    
    def _determine_test_pass(self, test_case: Dict, evaluation_results: Dict) -> bool:
        """Determine if test case passes based on evaluation results"""
        # Get pass criteria from test case or use defaults
        pass_criteria = test_case.get('pass_criteria', {})
        
        for metric_name, result in evaluation_results.items():
            if isinstance(result, dict) and 'score' in result:
                threshold = pass_criteria.get(metric_name, 0.5)  # Default threshold
                if result['score'] < threshold:
                    return False
        
        return True
    
    async def run_evaluation_batch(self, test_cases: List[Dict], model, run_id: str) -> List[Dict]:
        """Run evaluation on batch of test cases"""
        semaphore = asyncio.Semaphore(self.config.max_parallel)
        
        async def run_with_semaphore(test_case):
            async with semaphore:
                return await self.run_single_test(test_case, model)
        
        # Execute tests in parallel
        tasks = [run_with_semaphore(test_case) for test_case in test_cases]
        results = await asyncio.gather(*tasks, return_exceptions=True)
        
        # Process results and handle exceptions
        processed_results = []
        for i, result in enumerate(results):
            if isinstance(result, Exception):
                logger.error(f"Test case {i} failed with exception: {result}")
                processed_results.append({
                    'test_case_id': test_cases[i].get('id', f'test_{i}'),
                    'passed': False,
                    'error': str(result),
                    'timestamp': datetime.now()
                })
            else:
                processed_results.append(result)
        
        return processed_results
    
    def save_results_to_database(self, run_id: str, results: List[Dict], run_metadata: Dict):
        """Save evaluation results to database"""
        session = self.Session()
        
        try:
            # Calculate summary statistics
            total_tests = len(results)
            passed_tests = sum(1 for r in results if r.get('passed', False))
            failed_tests = total_tests - passed_tests
            
            # Calculate average score across all metrics
            all_scores = []
            for result in results:
                eval_results = result.get('evaluation_results', {})
                for metric_name, metric_result in eval_results.items():
                    if isinstance(metric_result, dict) and 'score' in metric_result:
                        all_scores.append(metric_result['score'])
            
            average_score = sum(all_scores) / len(all_scores) if all_scores else 0.0
            
            # Create evaluation run record
            eval_run = EvaluationRun(
                run_id=run_id,
                model_name=self.config.model_name,
                model_version=self.config.model_version,
                test_suite=self.config.test_suite_path,
                start_time=run_metadata['start_time'],
                end_time=run_metadata['end_time'],
                status='completed',
                total_test_cases=total_tests,
                passed_test_cases=passed_tests,
                failed_test_cases=failed_tests,
                average_score=average_score,
                config=json.dumps(asdict(self.config))
            )
            session.add(eval_run)
            session.flush()
            
            # Create test result records
            for result in results:
                test_result = TestResult(
                    run_id=run_id,
                    test_case_id=result['test_case_id'],
                    test_name=result['test_name'],
                    category=result.get('category'),
                    input_text=result['input'],
                    expected_output=result.get('expected_output'),
                    actual_output=result.get('actual_output'),
                    passed=result.get('passed', False),
                    execution_time=result.get('execution_time'),
                    timestamp=result['timestamp']
                )
                session.add(test_result)
                session.flush()
                
                # Create metric result records
                eval_results = result.get('evaluation_results', {})
                for metric_name, metric_result in eval_results.items():
                    if isinstance(metric_result, dict) and 'score' in metric_result:
                        metric_record = MetricResult(
                            test_result_id=test_result.id,
                            metric_name=metric_name,
                            score=metric_result['score'],
                            details=json.dumps(metric_result.get('details', {}))
                        )
                        session.add(metric_record)
            
            session.commit()
            logger.info(f"Saved results for run {run_id} to database")
            
        except Exception as e:
            session.rollback()
            logger.error(f"Error saving results to database: {e}")
            raise
        finally:
            session.close()
    
    def save_artifacts_to_s3(self, run_id: str, results: List[Dict]):
        """Save detailed results artifacts to S3"""
        if not self.s3_client or not self.config.s3_bucket:
            return
        
        try:
            # Create comprehensive results file
            artifacts = {
                'run_id': run_id,
                'model_name': self.config.model_name,
                'model_version': self.config.model_version,
                'timestamp': datetime.now().isoformat(),
                'config': asdict(self.config),
                'results': results
            }
            
            # Upload to S3
            key = f"evaluation_runs/{run_id}/results.json"
            self.s3_client.put_object(
                Bucket=self.config.s3_bucket,
                Key=key,
                Body=json.dumps(artifacts, indent=2, default=str),
                ContentType='application/json'
            )
            
            logger.info(f"Saved artifacts for run {run_id} to S3: {key}")
            
        except Exception as e:
            logger.error(f"Error saving artifacts to S3: {e}")
    
    async def run_full_evaluation(self, model) -> str:
        """Execute complete evaluation pipeline"""
        run_id = f"{self.config.model_name}_{self.config.model_version}_{datetime.now().strftime('%Y%m%d_%H%M%S')}"
        
        logger.info(f"Starting evaluation run: {run_id}")
        start_time = datetime.now()
        
        try:
            # Load test cases
            test_cases = self.load_test_suite(self.config.test_suite_path)
            logger.info(f"Loaded {len(test_cases)} test cases")
            
            # Process in batches
            all_results = []
            for i in range(0, len(test_cases), self.config.batch_size):
                batch = test_cases[i:i + self.config.batch_size]
                logger.info(f"Processing batch {i//self.config.batch_size + 1}/{(len(test_cases) + self.config.batch_size - 1)//self.config.batch_size}")
                
                batch_results = await self.run_evaluation_batch(batch, model, run_id)
                all_results.extend(batch_results)
            
            end_time = datetime.now()
            
            # Save results
            run_metadata = {
                'start_time': start_time,
                'end_time': end_time,
                'duration': (end_time - start_time).total_seconds()
            }
            
            self.save_results_to_database(run_id, all_results, run_metadata)
            
            if self.config.save_artifacts:
                self.save_artifacts_to_s3(run_id, all_results)
            
            # Log summary
            total_tests = len(all_results)
            passed_tests = sum(1 for r in all_results if r.get('passed', False))
            success_rate = (passed_tests / total_tests * 100) if total_tests > 0 else 0
            
            logger.info(f"Evaluation completed: {run_id}")
            logger.info(f"Results: {passed_tests}/{total_tests} passed ({success_rate:.1f}%)")
            logger.info(f"Duration: {run_metadata['duration']:.1f} seconds")
            
            return run_id
            
        except Exception as e:
            logger.error(f"Evaluation run failed: {e}")
            # Update database with failure status
            session = self.Session()
            try:
                eval_run = EvaluationRun(
                    run_id=run_id,
                    model_name=self.config.model_name,
                    model_version=self.config.model_version,
                    test_suite=self.config.test_suite_path,
                    start_time=start_time,
                    end_time=datetime.now(),
                    status='failed',
                    error_message=str(e),
                    config=json.dumps(asdict(self.config))
                )
                session.add(eval_run)
                session.commit()
            except Exception as db_error:
                logger.error(f"Failed to save error status to database: {db_error}")
            finally:
                session.close()
            
            raise
    
    def generate_evaluation_report(self, run_id: str) -> pd.DataFrame:
        """Generate comprehensive evaluation report"""
        session = self.Session()
        
        try:
            # Query results
            query = """
            SELECT 
                tr.test_case_id,
                tr.test_name,
                tr.category,
                tr.passed,
                tr.execution_time,
                mr.metric_name,
                mr.score
            FROM test_results tr
            JOIN metric_results mr ON tr.id = mr.test_result_id
            WHERE tr.run_id = :run_id
            """
            
            df = pd.read_sql(query, self.engine, params={'run_id': run_id})
            
            if df.empty:
                return pd.DataFrame()
            
            # Pivot to get metrics as columns
            pivot_df = df.pivot_table(
                index=['test_case_id', 'test_name', 'category', 'passed', 'execution_time'],
                columns='metric_name',
                values='score',
                aggfunc='first'
            ).reset_index()
            
            return pivot_df
            
        except Exception as e:
            logger.error(f"Error generating report: {e}")
            return pd.DataFrame()
        finally:
            session.close()

# Example usage
async def main():
    # Configuration
    config = EvaluationConfig(
        model_name="gpt-4",
        model_version="1.0",
        test_suite_path="test_cases.json",
        metrics=["bleu", "rouge", "bertscore", "f1_score"],
        database_url="postgresql://user:password@localhost/evaluations",
        s3_bucket="my-evaluation-bucket",
        batch_size=5,
        max_parallel=3
    )
    
    # Initialize pipeline
    pipeline = EvaluationPipeline(config)
    
    # Mock model for demonstration
    class MockModel:
        async def generate_async(self, input_text):
            # Simulate async generation
            await asyncio.sleep(0.1)
            return f"Generated response for: {input_text[:50]}..."
    
    model = MockModel()
    
    # Run evaluation
    run_id = await pipeline.run_full_evaluation(model)
    
    # Generate report
    report_df = pipeline.generate_evaluation_report(run_id)
    print(report_df)

if __name__ == "__main__":
    asyncio.run(main())
```

### Written Content 9.1: Building Production-Ready Evaluation Systems

Implementing LLM evaluation at scale requires robust infrastructure that can handle continuous testing, large datasets, and integration with existing development workflows. The key is building systems that are both comprehensive and maintainable.

**Infrastructure Considerations:**

Production evaluation systems must handle several challenging requirements:

1. **Scalability**: Processing thousands of test cases efficiently requires parallel execution, batching strategies, and resource management
2. **Reliability**: Evaluation runs should be fault-tolerant, with proper error handling and retry mechanisms  
3. **Observability**: Comprehensive logging and monitoring enable debugging and performance optimization
4. **Integration**: Seamless integration with CI/CD pipelines ensures evaluation happens automatically on code changes

**Data Management Strategy:**

Effective evaluation generates large volumes of data that must be properly stored and analyzed:

- **Structured Storage**: Use relational databases for queryable metrics and metadata
- **Artifact Storage**: Store detailed outputs and logs in object storage for deep analysis
- **Data Retention**: Implement retention policies to manage storage costs while preserving historical trends
- **Access Control**: Secure sensitive evaluation data while enabling team collaboration

**Automation and Continuous Evaluation:**

Manual evaluation processes don't scale in fast-moving development environments. Key automation strategies include:

- **Triggered Evaluations**: Automatically run evaluations on model updates, prompt changes, or data modifications
- **Progressive Testing**: Start with quick smoke tests before running comprehensive evaluation suites
- **Regression Detection**: Alert teams when performance drops below established baselines
- **Report Generation**: Automatically generate and distribute evaluation reports to stakeholders

The goal is creating evaluation systems that provide timely, actionable feedback to development teams while maintaining high standards for reliability and reproducibility.

---

## Summary Slide: Key Takeaways

### Your LLM Evaluation Toolkit
**3 Levels of Evaluation:**
1. **Unit Tests** - Automated constraint checking
2. **Human + Model Evaluation** - Quality assessment at scale
3. **A/B Testing** - Real-world performance validation

**Essential Metrics:**
- Reference-based: BLEU, ROUGE, BERTScore
- Reference-free: Fluency, Coherence, Diversity
- Task-specific: Accuracy, Relevance, Safety

**Implementation Essentials:**
- Multiple complementary metrics
- Statistical significance testing
- Automated pipelines with human oversight
- Continuous monitoring and improvement

**Remember:** No single metric tells the whole story. Build robust evaluation systems that combine automated assessment with human judgment and real-world testing.

---

## Appendix: Resources and Templates

### A.1: Test Case Template (JSON)
```json
{
  "test_cases": [
    {
      "id": "test_001",
      "name": "Basic Summarization Test",
      "category": "summarization",
      "input": "Please summarize the following article in 50 words: [ARTICLE_TEXT]",
      "expected_output": "Expected summary here...",
      "pass_criteria": {
        "bleu": 0.3,
        "rouge": 0.4,
        "length": 55
      },
      "tags": ["basic", "summarization", "length_constraint"]
    }
  ]
}
```

### A.2: Evaluation Report Template
```markdown
# LLM Evaluation Report

**Model:** GPT-4 v1.2
**Test Suite:** Customer Support QA
**Date:** 2025-01-15
**Duration:** 2.3 hours

## Executive Summary
- **Total Tests:** 1,247
- **Pass Rate:** 84.2%
- **Average Quality Score:** 7.8/10
- **Key Issues:** Length compliance (12% failures)

## Metric Results
| Metric | Average Score | Baseline | Change |
|--------|---------------|----------|--------|
| BLEU-4 | 0.654 | 0.621 | +5.3% |
| ROUGE-L | 0.721 | 0.689 | +4.6% |
| BERTScore | 0.832 | 0.798 | +4.3% |

## Failure Analysis
1. **Length Violations (12%):** Responses exceeded 100-word limit
2. **Factual Errors (5%):** Incorrect product information
3. **Format Issues (3%):** Missing required JSON structure

## Recommendations
1. Implement length penalty in generation
2. Update product knowledge base
3. Add format validation layer
```

### A.3: CI/CD Integration Script
```bash
#!/bin/bash
# llm-evaluation-pipeline.sh

echo "Starting LLM Evaluation Pipeline..."

# Set environment variables
export MODEL_NAME="gpt-4"
export MODEL_VERSION=$1
export TEST_SUITE="tests/qa_test_suite.json"

# Run evaluation
python -m llm_evaluator \
  --model-name $MODEL_NAME \
  --model-version $MODEL_VERSION \
  --test-suite $TEST_SUITE \
  --output-format json \
  --save-artifacts

# Check if evaluation passed threshold
PASS_RATE=$(python -c "
import json
with open('eval_results.json') as f:
    data = json.load(f)
print(data['pass_rate'])
")

THRESHOLD=0.85
if (( $(echo "$PASS_RATE < $THRESHOLD" | bc -l) )); then
    echo "Evaluation failed: Pass rate $PASS_RATE below threshold $THRESHOLD"
    exit 1
else
    echo "Evaluation passed: Pass rate $PASS_RATE"
    exit 0
fi
```

---

This comprehensive course content provides everything needed to implement systematic LLM evaluation processes, from basic unit testing to advanced A/B testing frameworks. The combination of theoretical knowledge, practical code examples, and real-world implementation guidance ensures students can immediately apply these concepts in their own projects.