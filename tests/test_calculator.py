"""
Test suite for the Calculator class.
"""

import pytest

from calculator.calculator import Calculator, InvalidInputException


@pytest.fixture
def calc():
    """Fixture to create a Calculator instance for tests."""
    return Calculator()


class TestAddition:
    """Tests for the add method."""

    def test_add_positive_numbers(self, calc):
        """Test adding two positive numbers."""
        # Arrange
        a = 5
        b = 3
        expected = 8

        # Act
        result = calc.add(a, b)

        # Assert
        assert result == expected

    def test_add_negative_numbers(self, calc):
        """Test adding two negative numbers."""
        # Arrange
        a = -5
        b = -3
        expected = -8

        # Act
        result = calc.add(a, b)

        # Assert
        assert result == expected

    def test_add_positive_and_negative(self, calc):
        """Test adding positive and negative numbers."""
        # Arrange
        a = 5
        b = -3
        expected = 2

        # Act
        result = calc.add(a, b)

        # Assert
        assert result == expected

    def test_add_negative_and_positive(self, calc):
        """Test adding negative and positive numbers."""
        # Arrange
        a = -5
        b = 3
        expected = -2

        # Act
        result = calc.add(a, b)

        # Assert
        assert result == expected

    def test_add_positive_with_zero(self, calc):
        """Test adding positive number with zero."""
        # Arrange
        a = 5
        b = 0
        expected = 5

        # Act
        result = calc.add(a, b)

        # Assert
        assert result == expected

    def test_add_zero_with_positive(self, calc):
        """Test adding zero with positive number."""
        # Arrange
        a = 0
        b = 5
        expected = 5

        # Act
        result = calc.add(a, b)

        # Assert
        assert result == expected

    def test_add_floats(self, calc):
        """Test adding floating point numbers."""
        # Arrange
        a = 2.5
        b = 3.7
        expected = 6.2

        # Act
        result = calc.add(a, b)

        # Assert
        assert result == pytest.approx(expected)

    def test_add_boundary_values_valid(self, calc):
        """Test adding boundary values 1000000 and -1000000 succeeds."""
        assert calc.add(1000000, 0) == 1000000
        assert calc.add(-1000000, 0) == -1000000
        assert calc.add(0, 1000000) == 1000000
        assert calc.add(0, -1000000) == -1000000

    def test_add_exceeds_max_value_raises_exception(self, calc):
        """Test adding value greater than 1000000 raises InvalidInputException."""
        # Arrange
        a = 1000001
        b = 1

        # Act & Assert
        with pytest.raises(InvalidInputException):
            calc.add(a, b)

        with pytest.raises(InvalidInputException):
            calc.add(1, 1000001)

    def test_add_below_min_value_raises_exception(self, calc):
        """Test adding value less than -1000000 raises InvalidInputException."""
        # Arrange
        a = -1000001
        b = 1

        # Act & Assert
        with pytest.raises(InvalidInputException):
            calc.add(a, b)

        with pytest.raises(InvalidInputException):
            calc.add(1, -1000001)


class TestSubtraction:
    """Tests for the subtract method."""

    def test_subtract_positive_numbers(self, calc):
        """Test subtracting positive numbers."""
        # Arrange
        a = 10
        b = 3
        expected = 7

        # Act
        result = calc.subtract(a, b)

        # Assert
        assert result == expected

    def test_subtract_reverse_order(self, calc):
        """Test subtracting when second operand is larger than first."""
        assert calc.subtract(3, 10) == -7

    def test_subtract_boundary_values_valid(self, calc):
        """Test subtracting boundary values 1000000 and -1000000 succeeds."""
        assert calc.subtract(1000000, 0) == 1000000
        assert calc.subtract(-1000000, 0) == -1000000
        assert calc.subtract(0, 1000000) == -1000000
        assert calc.subtract(0, -1000000) == 1000000

    def test_subtract_exceeds_max_value_raises_exception(self, calc):
        """Test subtracting value greater than 1000000 raises InvalidInputException."""
        # Arrange
        a = 1000001
        b = 1

        # Act & Assert
        with pytest.raises(InvalidInputException):
            calc.subtract(a, b)

        with pytest.raises(InvalidInputException):
            calc.subtract(1, 1000001)

    def test_subtract_below_min_value_raises_exception(self, calc):
        """Test subtracting value less than -1000000 raises InvalidInputException."""
        # Arrange
        a = -1000001
        b = 1

        # Act & Assert
        with pytest.raises(InvalidInputException):
            calc.subtract(a, b)

        with pytest.raises(InvalidInputException):
            calc.subtract(1, -1000001)


class TestMultiplication:
    """Tests for the multiply method."""

    def test_multiply_positive_numbers(self, calc):
        """Test multiplying positive numbers."""
        # Arrange
        a = 4
        b = 5
        expected = 20

        # Act
        result = calc.multiply(a, b)

        # Assert
        assert result == expected

    def test_multiply_with_zero_and_negative(self, calc):
        """Test multiplying with zero and negative numbers."""
        assert calc.multiply(0, 5) == 0
        assert calc.multiply(5, 0) == 0
        assert calc.multiply(-4, 3) == -12
        assert calc.multiply(4, -3) == -12

    def test_multiply_boundary_values_valid(self, calc):
        """Test multiplying boundary values 1000000 and -1000000 succeeds."""
        assert calc.multiply(1000000, 1) == 1000000
        assert calc.multiply(-1000000, 1) == -1000000
        assert calc.multiply(1, 1000000) == 1000000
        assert calc.multiply(1, -1000000) == -1000000

    def test_multiply_exceeds_max_value_raises_exception(self, calc):
        """Test multiplying value greater than 1000000 raises InvalidInputException."""
        # Arrange
        a = 1000001
        b = 1

        # Act & Assert
        with pytest.raises(InvalidInputException):
            calc.multiply(a, b)

        with pytest.raises(InvalidInputException):
            calc.multiply(1, 1000001)

    def test_multiply_below_min_value_raises_exception(self, calc):
        """Test multiplying value less than -1000000 raises InvalidInputException."""
        # Arrange
        a = -1000001
        b = 1

        # Act & Assert
        with pytest.raises(InvalidInputException):
            calc.multiply(a, b)

        with pytest.raises(InvalidInputException):
            calc.multiply(1, -1000001)


class TestDivision:
    """Tests for the divide method."""

    def test_divide_positive_numbers(self, calc):
        """Test dividing positive numbers."""
        # Arrange
        a = 10
        b = 2
        expected = 5.0

        # Act
        result = calc.divide(a, b)

        # Assert
        assert result == pytest.approx(expected)

    def test_divide_non_trivial_values(self, calc):
        """Test dividing non-trivial values to catch arithmetic/return mutants."""
        assert calc.divide(9, 3) == pytest.approx(3.0)
        assert calc.divide(3, 9) == pytest.approx(1.0 / 3.0)
        assert calc.divide(-10, 2) == pytest.approx(-5.0)
        assert calc.divide(10, -2) == pytest.approx(-5.0)
        assert calc.divide(0, 5) == pytest.approx(0.0)

    def test_divide_by_zero_raises_value_error(self, calc):
        """Test dividing by zero raises ValueError."""
        # Arrange
        a = 10
        b = 0

        # Act & Assert
        with pytest.raises(ValueError):
            calc.divide(a, b)

    def test_divide_boundary_values_valid(self, calc):
        """Test dividing boundary values 1000000 and -1000000 succeeds."""
        assert calc.divide(1000000, 1) == pytest.approx(1000000.0)
        assert calc.divide(-1000000, 1) == pytest.approx(-1000000.0)
        assert calc.divide(1, 1000000) == pytest.approx(1e-6)
        assert calc.divide(1, -1000000) == pytest.approx(-1e-6)

    def test_divide_exceeds_max_value_raises_exception(self, calc):
        """Test dividing value greater than 1000000 raises InvalidInputException."""
        # Arrange
        a = 1000001
        b = 1

        # Act & Assert
        with pytest.raises(InvalidInputException):
            calc.divide(a, b)

        with pytest.raises(InvalidInputException):
            calc.divide(1, 1000001)

    def test_divide_below_min_value_raises_exception(self, calc):
        """Test dividing value less than -1000000 raises InvalidInputException."""
        # Arrange
        a = -1000001
        b = 1

        # Act & Assert
        with pytest.raises(InvalidInputException):
            calc.divide(a, b)

        with pytest.raises(InvalidInputException):
            calc.divide(1, -1000001)
