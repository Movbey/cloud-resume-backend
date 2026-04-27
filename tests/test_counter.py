import json
import os
import boto3
import pytest
from moto import mock_aws


@pytest.fixture
def aws_env():
    with mock_aws():
        os.environ["TABLE_NAME"] = "test-visitors"
        os.environ["AWS_DEFAULT_REGION"] = "us-east-1"
        client = boto3.client("dynamodb", region_name="us-east-1")
        client.create_table(
            TableName="test-visitors",
            KeySchema=[{"AttributeName": "id", "KeyType": "HASH"}],
            AttributeDefinitions=[{"AttributeName": "id", "AttributeType": "S"}],
            BillingMode="PAY_PER_REQUEST",
        )
        yield


def _import_handler():
    """Import fresh to pick up mocked boto3."""
    import importlib
    mod = importlib.import_module("infra.lambda.counter")
    importlib.reload(mod)
    return mod.handler


def test_first_visit(aws_env):
    handler = _import_handler()
    result = handler({}, None)
    body = json.loads(result["body"])
    assert result["statusCode"] == 200
    assert body["count"] == 1


def test_multiple_visits(aws_env):
    handler = _import_handler()
    handler({}, None)
    handler({}, None)
    result = handler({}, None)
    body = json.loads(result["body"])
    assert body["count"] == 3
