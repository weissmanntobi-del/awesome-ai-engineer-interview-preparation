class TransientError(Exception):
    pass

def call_with_retry(operation, sleep, attempts: int = 3, base: float = 0.1):
    raise NotImplementedError("Implement the exercise")
