"""
Test suite for the Calculator class.
"""

import pytest
from calculator.calculator import Calculator, InvalidInputException


class TestAddition:
    """Tests for the add method."""

    def test_add_positive_numbers(self):
        """Test adding two positive numbers."""
        # Arrange
        calc = Calculator()
        a = 5
        b = 3
        expected = 8

        # Act
        result = calc.add(a, b)

        # Assert
        assert result == expected

    def test_add_negative_numbers(self):
        """Test adding two negative numbers."""
        # Arrange
        calc = Calculator()
        a = -5
        b = -3
        expected = -8

        # Act
        result = calc.add(a, b)

        # Assert
        assert result == expected

    def test_add_positive_and_negative(self):
        """Test adding positive and negative numbers."""
        # Arrange
        calc = Calculator()
        a = 5
        b = -3
        expected = 2

        # Act
        result = calc.add(a, b)

        # Assert
        assert result == expected

    def test_add_negative_and_positive(self):
        """Test adding negative and positive numbers."""
        # Arrange
        calc = Calculator()
        a = -5
        b = 3
        expected = -2

        # Act
        result = calc.add(a, b)

        # Assert
        assert result == expected

    def test_add_positive_with_zero(self):
        """Test adding positive number with zero."""
        # Arrange
        calc = Calculator()
        a = 5
        b = 0
        expected = 5

        # Act
        result = calc.add(a, b)

        # Assert
        assert result == expected

    def test_add_zero_with_positive(self):
        """Test adding zero with positive number."""
        # Arrange
        calc = Calculator()
        a = 0
        b = 5
        expected = 5

        # Act
        result = calc.add(a, b)

        # Assert
        assert result == expected

    def test_add_floats(self):
        """Test adding floating point numbers."""
        # Arrange
        calc = Calculator()
        a = 2.5
        b = 3.7
        expected = 6.2

        # Act
        result = calc.add(a, b)

        # Assert
        assert result == pytest.approx(expected)


def assert_out_of_range(operation, a, b):
    """Assert that the operation rejects the inputs with a range error."""
    with pytest.raises(InvalidInputException, match="outside the valid range"):
        operation(a, b)


class TestAdditionRange:
    """Range validation tests for the add method."""

    @pytest.mark.parametrize("a, b, expected", [
        (1000000, 0, 1000000),
        (0, 1000000, 1000000),
        (-1000000, 0, -1000000),
        (0, -1000000, -1000000),
    ])
    def test_add_accepts_boundary_values(self, a, b, expected):
        """Values exactly on the boundary are valid."""
        # Arrange
        calc = Calculator()

        # Act
        result = calc.add(a, b)

        # Assert
        assert result == expected

    @pytest.mark.parametrize("a, b", [
        (1000001, 0), (0, 1000001), (-1000001, 0), (0, -1000001),
    ])
    def test_add_rejects_out_of_range(self, a, b):
        """Values just outside the boundary raise InvalidInputException."""
        # Arrange
        calc = Calculator()

        # Act / Assert
        assert_out_of_range(calc.add, a, b)


class TestSubtraction:
    """Tests for the subtract method."""

    @pytest.mark.parametrize("a, b, expected", [
        (10, 3, 7),
        (3, 10, -7),
        (-5, -3, -2),
        (5, -3, 8),
        (-5, 3, -8),
        (5, 0, 5),
        (0, 5, -5),
    ])
    def test_subtract_numbers(self, a, b, expected):
        """Test subtracting numbers of various signs."""
        # Arrange
        calc = Calculator()

        # Act
        result = calc.subtract(a, b)

        # Assert
        assert result == expected

    def test_subtract_floats(self):
        """Test subtracting floating point numbers."""
        # Arrange
        calc = Calculator()

        # Act
        result = calc.subtract(5.5, 2.2)

        # Assert
        assert result == pytest.approx(3.3)

    @pytest.mark.parametrize("a, b, expected", [
        (1000000, 0, 1000000),
        (0, 1000000, -1000000),
        (-1000000, 0, -1000000),
        (0, -1000000, 1000000),
    ])
    def test_subtract_accepts_boundary_values(self, a, b, expected):
        """Values exactly on the boundary are valid."""
        # Arrange
        calc = Calculator()

        # Act
        result = calc.subtract(a, b)

        # Assert
        assert result == expected

    @pytest.mark.parametrize("a, b", [
        (1000001, 0), (0, 1000001), (-1000001, 0), (0, -1000001),
    ])
    def test_subtract_rejects_out_of_range(self, a, b):
        """Values just outside the boundary raise InvalidInputException."""
        # Arrange
        calc = Calculator()

        # Act / Assert
        assert_out_of_range(calc.subtract, a, b)


class TestMultiplication:
    """Tests for the multiply method."""

    @pytest.mark.parametrize("a, b, expected", [
        (4, 5, 20),
        (-4, -5, 20),
        (4, -5, -20),
        (-4, 5, -20),
        (7, 0, 0),
        (0, 7, 0),
        (7, 1, 7),
    ])
    def test_multiply_numbers(self, a, b, expected):
        """Test multiplying numbers of various signs."""
        # Arrange
        calc = Calculator()

        # Act
        result = calc.multiply(a, b)

        # Assert
        assert result == expected

    def test_multiply_floats(self):
        """Test multiplying floating point numbers."""
        # Arrange
        calc = Calculator()

        # Act
        result = calc.multiply(2.5, 4.2)

        # Assert
        assert result == pytest.approx(10.5)

    @pytest.mark.parametrize("a, b, expected", [
        (1000000, 1, 1000000),
        (1, 1000000, 1000000),
        (-1000000, 1, -1000000),
        (1, -1000000, -1000000),
    ])
    def test_multiply_accepts_boundary_values(self, a, b, expected):
        """Values exactly on the boundary are valid."""
        # Arrange
        calc = Calculator()

        # Act
        result = calc.multiply(a, b)

        # Assert
        assert result == expected

    @pytest.mark.parametrize("a, b", [
        (1000001, 1), (1, 1000001), (-1000001, 1), (1, -1000001),
    ])
    def test_multiply_rejects_out_of_range(self, a, b):
        """Values just outside the boundary raise InvalidInputException."""
        # Arrange
        calc = Calculator()

        # Act / Assert
        assert_out_of_range(calc.multiply, a, b)


class TestDivision:
    """Tests for the divide method."""

    @pytest.mark.parametrize("a, b, expected", [
        (10, 2, 5.0),
        (-10, -2, 5.0),
        (10, -2, -5.0),
        (-10, 2, -5.0),
        (0, 5, 0.0),
        (7, 1, 7.0),
        (1, 4, 0.25),
    ])
    def test_divide_numbers(self, a, b, expected):
        """Test dividing numbers of various signs."""
        # Arrange
        calc = Calculator()

        # Act
        result = calc.divide(a, b)

        # Assert
        assert result == expected

    def test_divide_by_zero_raises_value_error(self):
        """Dividing by zero raises ValueError with a clear message."""
        # Arrange
        calc = Calculator()

        # Act / Assert
        with pytest.raises(ValueError, match="^Cannot divide by zero$"):
            calc.divide(10, 0)

    @pytest.mark.parametrize("a, b, expected", [
        (1000000, 1, 1000000.0),
        (-1000000, 1, -1000000.0),
        (1, 1000000, 0.000001),
        (1, -1000000, -0.000001),
    ])
    def test_divide_accepts_boundary_values(self, a, b, expected):
        """Values exactly on the boundary are valid."""
        # Arrange
        calc = Calculator()

        # Act
        result = calc.divide(a, b)

        # Assert
        assert result == pytest.approx(expected)

    @pytest.mark.parametrize("a, b", [
        (1000001, 1), (1, 1000001), (-1000001, 1), (1, -1000001),
    ])
    def test_divide_rejects_out_of_range(self, a, b):
        """Values just outside the boundary raise InvalidInputException."""
        # Arrange
        calc = Calculator()

        # Act / Assert
        assert_out_of_range(calc.divide, a, b)

    def test_divide_checks_range_before_zero(self):
        """An out-of-range numerator is reported even when b is zero."""
        # Arrange
        calc = Calculator()

        # Act / Assert
        assert_out_of_range(calc.divide, 1000001, 0)


class TestRangeConstants:
    """Tests for the range constants and the error message."""

    def test_constants(self):
        """The valid range is [-1,000,000, 1,000,000]."""
        # Arrange / Act / Assert
        assert Calculator.MAX_VALUE == 1000000
        assert Calculator.MIN_VALUE == -1000000

    def test_error_message_contains_value_and_range(self):
        """The message reports the offending value and the valid range."""
        # Arrange
        calc = Calculator()
        expected = "Input 1000001 is outside the valid range [-1000000, 1000000]"

        # Act / Assert
        with pytest.raises(InvalidInputException) as error:
            calc.add(1000001, 0)
        assert str(error.value) == expected
