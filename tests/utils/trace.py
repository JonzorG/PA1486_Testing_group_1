def trace(feature_id, test_id):
    def decorator(func):
        func._trace = {"feature_id": feature_id, "test_id": test_id}
        return func
    return decorator



