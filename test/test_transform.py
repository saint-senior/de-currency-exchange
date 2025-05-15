from src.transform import lambda_handler

def test_lambda_handler():
    event = {
        "eur": {
            "rate": 1.17,
            "reverse_rate": 0.85
        }
        # same format for other currencies
    }
    result = lambda_handler(event, {})
    print(result)
    assert result == event["eur"]["reverse_rate"]