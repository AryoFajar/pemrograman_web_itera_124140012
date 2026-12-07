class ServiceError(Exception):
    """Error logika bisnis yang dipetakan ke HTTP status oleh views."""
    status_code = 400

    def __init__(self, field, message):
        super().__init__(message)
        self.field = field
        self.message = message

    def to_dict(self):
        return {'errors': {self.field: [self.message]}}


class NotFoundError(ServiceError):
    status_code = 404


class ConflictError(ServiceError):
    status_code = 409
