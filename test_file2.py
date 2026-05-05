import pytest

def test_secondMethod1():
    p = "Pradip"
    print(p)

@pytest.mark.order(4)
@pytest.mark.sample
@pytest.mark.regression
def test_secondMethod2():
    print("Hello World 4")

@pytest.mark.order(3)
# @pytest.mark.skip
def test_secondMethod3():
    print("Hello World 3")

@pytest.mark.order(2)
@pytest.mark.sample
def test_secondMethod4():
    print("Hello World 2")

@pytest.mark.order(-1)
@pytest.mark.regression
def test_secondMethod5():
    print("Hello World")