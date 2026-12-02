
import pytest

from utils.databricks_client import execute_query


@pytest.mark.parametrize(
    "table_name, expected_count",
    [
        ("products", 30),
        ("reviews", 100),
        ("manual_chunks", 4)
    ]
)
def test_databricks_table_record_counts(table_name, expected_count):

    query = f"""
        SELECT COUNT(*)
        FROM productpulse.rag.{table_name}
    """

    result = execute_query(query)

    assert result is not None
    assert result[0][0] == expected_count
