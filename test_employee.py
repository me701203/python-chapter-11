import pytest
from employee import Employee

@pytest.fixture
def default_employee():
    """it defines an employee"""
    employee = Employee('mohamad', 'ebrahimi', 80000)
    return employee

def test_give_default_raise(default_employee):
    """tests if default raise works correctly."""
    default_employee.give_raise()
    assert default_employee.annual_salary == 85000

def test_give_custom_raise(default_employee):
    """tests if give raise works well with a given amount"""
    default_employee.give_raise(8000)
    assert default_employee.annual_salary == 88000