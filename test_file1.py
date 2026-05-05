import pytest

@pytest.fixture(scope = 'session')    #execute the fixture at the start of the test case
def preCondition():
    print("I'm in pre condition")

@pytest.fixture()
def pre_Condition_2():
    print("I'm in pre condition 2")

@pytest.mark.order(-2)
def test_SecondMethod(preCondition, pre_Condition_2): #Execute the fixture belore each test case)
    print('Hellow World -2')

@pytest.mark.order(-3)
def test_ThirdMethod(preCondition, pre_Condition_2):
    print('Hellow World -3')

