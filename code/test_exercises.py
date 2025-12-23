import pytest

# 1. 定义 fixture
@pytest.fixture
def sample_data():
    return [1, 2, 3]

# 2. 使用 fixture
def test_sum(sample_data):
    assert sum(sample_data) == 6
