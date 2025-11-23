# errors.py
class ATMError(Exception):
    """Base class for ATM-related exceptions."""
    pass

class AuthenticationError(ATMError):
    """Raised when login fails."""
    pass

class InsufficientFunds(ATMError):
    """Raised when trying to withdraw more than the balance."""
    pass

class InvalidAmount(ATMError):
    """Raised when an amount is invalid (negative or zero)."""
    pass

class AccountNotFound(ATMError):
    """Raised when an account ID is not found."""
    pass
