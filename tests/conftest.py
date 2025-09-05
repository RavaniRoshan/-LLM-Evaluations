"""
Test configuration and fixtures for the LLM Evaluations project.
"""

import os
import sys
from pathlib import Path

import pytest

# Add the src directory to the Python path
sys.path.insert(0, str(Path(__file__).parent.parent / "src"))

# Test data
TEST_DATA = {
    "reference_text": "The quick brown fox jumps over the lazy dog.",
    "similar_text": "A quick brown fox leaps over a sleepy dog.",
    "different_text": "The weather is beautiful today, isn't it?",
    "empty_text": "",
    "whitespace_text": "   \n  \t",
}

# Fixtures
@pytest.fixture(scope="session")
def test_data():
    """Provide test data for all tests."""
    return TEST_DATA


@pytest.fixture(scope="session")
def temp_dir(tmp_path_factory):
    """Create a temporary directory for test outputs."""
    return tmp_path_factory.mktemp("test_outputs")


# Configure logging for tests
def pytest_configure(config):
    """Configure pytest with custom settings."""
    # Add custom markers
    config.addinivalue_line(
        "markers",
        "slow: mark test as slow to run"
    )
    config.addinivalue_line(
        "markers",
        "integration: mark test as integration test"
    )


# Skip slow tests by default
def pytest_addoption(parser):
    """Add command-line options for pytest."""
    parser.addoption(
        "--run-slow",
        action="store_true",
        default=False,
        help="Run slow tests"
    )


def pytest_collection_modifyitems(config, items):
    """Skip slow tests unless --run-slow is given."""
    if config.getoption("--run-slow"):
        # --run-slow given in cli: do not skip slow tests
        return
    
    skip_slow = pytest.mark.skip(reason="need --run-slow option to run")
    for item in items:
        if "slow" in item.keywords:
            item.add_marker(skip_slow)


# Environment variable for tests that require API keys
@pytest.fixture(autouse=True, scope="session")
def setup_environment():
    """Set up environment variables for tests."""
    # Set test environment variables
    os.environ["TEST_ENV"] = "true"
    
    # Clean up after tests
    yield
    
    # Cleanup code if needed
    if os.environ.get("TEST_ENV") == "true":
        del os.environ["TEST_ENV"]
