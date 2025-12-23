太棒了！那我们就按“由浅入深”的路径一步步来。先把**基础与常用操作**吃透，等你回一句“下一步”，我再带你进阶到**参数化与 fixtures**。

# 第 1 步：pytest 基础与日常用法

## 1.1 写第一个测试 & 运行

新建文件 `test_basics.py`：

```python
# test_basics.py
def add(a, b):
    return a + b

def test_addition():
    assert add(2, 3) == 5
```

在命令行运行：

```bash
pytest -v                # 详细输出
pytest -q                # 安静模式（只显示通过/失败数）
pytest test_basics.py    # 只跑这个文件
```

## 1.2 测试发现规则（很重要）

* **文件**：必须是 `test_*.py` 或 `*_test.py`
* **函数**：以 `test_` 开头
* **类（可选）**：类名以 `Test` 开头，方法以 `test_` 开头，类里**不需要**写 `__init__` 和 `self` 参数

## 1.3 常见断言写法

```python
def test_numbers_and_strings():
    assert 1 + 1 == 2
    assert "py" in "pytest"
    assert len([1,2,3]) == 3
```

### 捕获异常

```python
import pytest

def test_raises():
    with pytest.raises(ValueError):
        int("abc")
```

### 浮点近似（避免精度坑）

```python
import math, pytest

def test_float():
    # 因为0.2+0.1== 0.30000000000000004，所以会返回Flase
    assert (0.1 + 0.2) == pytest.approx(0.3) # 允许绝对误差
    assert math.isclose(0.1 + 0.2, 0.3, rel_tol=1e-9) # 相对误差不超过10*9次方就可以接受
```

## 1.4 选择性运行测试（很实用）

```bash
pytest -k "add" -v                 # 运行名字里包含 add 的用例
pytest test_basics.py::test_addition -v   # 精确到单个测试（nodeid）
pytest -x                          # 遇到第一个失败就停止
pytest --maxfail=1                 # 同上，更灵活
pytest -lf                         # 只跑上次失败的用例（last-failed）
pytest -ff                         # 先跑上次失败的，再跑其余
```

## 1.5 查看失败详情（断言重写）

当断言失败，pytest 会自动展示表达式和变量值，无需写自定义消息：

```python
def test_fail_demo():
    x, y = 2, 3
    assert x == y  # 失败时会显示 x=2, y=3
```

## 1.6 用类分组测试（可选但常用）

```python
class TestCalc:
    def test_add(self):
        assert 1 + 2 == 3

    def test_sub(self):
        assert 5 - 2 == 3
```

---

# 动手练习（基础）

把下面内容放进 `test_exercises.py`，自己运行体会结果。

### 练习 A：断言与选择运行

```python
def square(x): return x * x

def test_square_basic():
    assert square(3) == 9
    assert square(-2) == 4

def test_square_fail_example():
    assert square(2) == 5  # 故意写错，看看失败输出
```

运行：

```bash
pytest -v test_exercises.py                    # 看失败长什么样
pytest -k "basic" -v                           # 只跑包含 basic 的测试
pytest test_exercises.py::test_square_basic -v # 精确到单个用例
```

### 练习 B：异常与近似

```python
import pytest, math

def reciprocal(x): return 1/x

def test_reciprocal_raises():
    with pytest.raises(ZeroDivisionError):
        reciprocal(0)

def test_float_approx():
    assert (0.1 + 0.2) == pytest.approx(0.3, abs=1e-12)
```

---

# 参考答案（可对照）

把你自己的答案跑过之后，再对照参考即可。

```python
# test_basics.py（或整合到你的文件里）
import pytest, math

def add(a, b): return a + b

def test_addition():
    assert add(2, 3) == 5

def test_membership_and_len():
    s = "pytest"
    assert "py" in s
    assert len(s) == 6

def test_raises():
    with pytest.raises(ValueError):
        int("abc")

def test_float_close():
    assert (0.1 + 0.2) == pytest.approx(0.3)
    assert math.isclose(0.1 + 0.2, 0.3, rel_tol=1e-9)
```
---

太好了！我们进入 **第 2 章：参数化测试（Parametrize）**。这是 pytest 最强大的功能之一，可以帮你**用一行代码测试多个输入/输出组合**，避免重复写很多测试函数。

---

# 第 2 章：参数化测试

## 2.1 基本概念

* 有些函数，你想对多组输入做测试：

```python
def add(a, b):
    return a + b

# 普通写法：
def test_add_1():
    assert add(1, 2) == 3

def test_add_2():
    assert add(-1, 1) == 0

def test_add_3():
    assert add(0, 0) == 0
```

问题：

* 重复写函数
* 可维护性差

**解决方案** → pytest 的 **参数化**。

---

## 2.2 基本用法

```python
import pytest

def add(a, b):
    return a + b

# 使用 @pytest.mark.parametrize
@pytest.mark.parametrize(
    "a,b,expected",  # 参数名列表
    [
        (1, 2, 3),
        (-1, 1, 0),
        (0, 0, 0)
    ]
)
def test_add(a, b, expected):
    assert add(a, b) == expected
```

解释：

* `@pytest.mark.parametrize` 把测试函数变成 **多组测试用例**
* pytest 会自动生成三次测试：

```
test_file.py::test_add[1-2-3] PASSED
test_file.py::test_add[-1-1-0] PASSED
test_file.py::test_add[0-0-0] PASSED
```

* 方括号里的 `[参数组合]` 是 pytest 自动生成的标识（nodeid）

---

## 2.3 优点

1. **减少重复代码**
2. **增加可读性**
3. **测试报告清晰**
4. **可扩展性强**：只需要在列表里添加新参数就能生成新用例

---

## 2.4 参数化多个参数

可以同时参数化多个变量，例如测试除法：

```python
@pytest.mark.parametrize("a,b,expected", [
    (10, 2, 5),
    (9, 3, 3),
    (7, 2, 3.5)
])
def test_div(a, b, expected):
    assert a / b == expected
```

* pytest 会自动跑三次
* nodeid 会显示参数组合，方便定位失败

---

## 2.5 参数化组合（多维参数）

* 可以参数化两个列表，实现 **笛卡尔积**：

```python
@pytest.mark.parametrize("x", [1,2])
@pytest.mark.parametrize("y", [10,20])
def test_multiply(x, y):
    assert x * y in [10,20,20,40]  # 检查乘法结果
```

* 总共会跑 2×2=4 个测试
* pytest 会自动组合 x 和 y

---

## 2.6 动手练习

在本地新建文件 `test_parametrize.py`：

```python
import pytest

def power(a, b):
    return a ** b

@pytest.mark.parametrize("a,b,expected", [
    (2, 3, 8),
    (3, 2, 9),
    (5, 0, 1)
])
def test_power(a, b, expected):
    assert power(a, b) == expected
```

运行：

```bash
pytest -v test_parametrize.py
```

你会看到三条独立的测试用例，每组参数单独执行。

---

✅ 总结：

* `@pytest.mark.parametrize` 可以批量生成测试
* 支持单参数、多参数、多组合
* 测试报告自动显示每组输入，定位问题非常方便

---

