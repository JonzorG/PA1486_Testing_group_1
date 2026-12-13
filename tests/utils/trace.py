def trace(req_id, test_id, expected):
    def decorator(func):
        func._trace = {"req_id": req_id, "test_id": test_id, "expected": expected }
        return func
    return decorator



