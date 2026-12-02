
import json
from unittest.mock import patch

from utils.productpulse_agent import generate_customer_answer


def test_generate_customer_answer_uses_qwen():
    sample_result = {
        "product_id": "P101",
        "product_name": "Samsung Galaxy S24",
        "price": 65000
    }

    with patch(
        "utils.productpulse_agent.call_ai",
        return_value="Samsung Galaxy S24 costs ₹65,000."
    ) as mock_ai:

        response = generate_customer_answer(
            "Show me product P101",
            sample_result
        )

    assert response == "Samsung Galaxy S24 costs ₹65,000."

    mock_ai.assert_called_once()

    prompt = mock_ai.call_args[0][1]

    assert "Show me product P101" in prompt
    assert "Samsung Galaxy S24" in prompt
    assert "65000" in prompt


def test_generate_customer_answer_identifies_sample_manual():
    sample_result = {
        "manual_context": "Reduce screen brightness to save battery."
    }

    with patch(
        "utils.productpulse_agent.call_ai",
        return_value="According to the sample product manual, reduce brightness."
    ) as mock_ai:

        response = generate_customer_answer(
            "How do I save battery?",
            sample_result
        )

    assert "sample product manual" in response

    prompt = mock_ai.call_args[0][1]

    assert "synthetic sample" in prompt
    assert "official" in prompt.lower()
