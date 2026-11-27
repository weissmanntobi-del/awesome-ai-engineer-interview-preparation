class TransientError(Exception):
    pass

def call_with_retry(operation, sleep, attempts: int = 3, base: float = 0.1):
    if attempts < 1 or base < 0:
        raise ValueError("invalid retry configuration")
    for i in range(attempts):
        try:
            return operation()
        except TransientError:
            if i == attempts - 1:
                raise
            sleep(base * 2 ** i)
