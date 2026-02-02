from src.validators import validate_inputs, ValidationError

try:
    data = validate_inputs(
        symbol="btcusdt",
        side="buy",
        order_type="limit",
        quantity="0.01",
        price="80000"
    )
    print("✅ Validation passed:", data)

except ValidationError as e:
    print("❌ Validation error:", e)
