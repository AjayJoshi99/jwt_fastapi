import pytest
from unittest.mock import Mock


@pytest.fixture
def mock_db():
    db = Mock()

    context = Mock()
    context.__enter__ = Mock(return_value=db)
    context.__exit__ = Mock(return_value=None)

    db.begin.return_value = context

    return db