
import pytest
from unittest.mock import patch

from utils import databricks_client


def test_missing_databricks_credentials():
    with patch.dict(
        "os.environ",
        {
            "DATABRICKS_SERVER_HOSTNAME": "",
            "DATABRICKS_HTTP_PATH": "",
            "DATABRICKS_TOKEN": ""
        },
        clear=False
    ):

        with pytest.raises(
            ValueError,
            match="Databricks credentials are missing"
        ):
            databricks_client.get_databricks_connection()


def test_databricks_connection_uses_configured_credentials():
    with patch.dict(
        "os.environ",
        {
            "DATABRICKS_SERVER_HOSTNAME": "example.cloud.databricks.com",
            "DATABRICKS_HTTP_PATH": "/sql/1.0/warehouses/test",
            "DATABRICKS_TOKEN": "test-token"
        },
        clear=False
    ):

        with patch.object(
            databricks_client.sql,
            "connect"
        ) as mock_connect:

            databricks_client.get_databricks_connection()

            mock_connect.assert_called_once_with(
                server_hostname="example.cloud.databricks.com",
                http_path="/sql/1.0/warehouses/test",
                access_token="test-token"
            )
