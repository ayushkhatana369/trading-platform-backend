class AppException(Exception):
    """
    Base application exception.
    """
    def __init__(self, message: str):
        self.message = message
        super().__init__(message)


class NotFoundException(AppException):
    pass


class ValidationException(AppException):
    pass


class MarketDataException(AppException):
    pass


class BacktestException(AppException):
    pass
