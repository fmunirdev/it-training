from unittest.mock import Mock, patch

from mysql.connector import Error

import app


def test_home_renders_dashboard():
    response = app.app.test_client().get("/")

    assert response.status_code == 200
    assert b"Everything is running smoothly." in response.data


@patch("app.database_connection")
def test_db_check_returns_success(mock_database_connection):
    connection = Mock()
    cursor = Mock()
    connection.is_connected.return_value = True
    connection.cursor.return_value = cursor
    mock_database_connection.return_value = connection

    response = app.app.test_client().get("/db-check")

    assert response.status_code == 200
    assert response.json == {
        "status": "ok",
        "message": "Connected to MySQL",
    }
    cursor.execute.assert_called_once_with("SELECT 1")
    cursor.fetchone.assert_called_once_with()
    cursor.close.assert_called_once_with()
    connection.close.assert_called_once_with()


@patch("app.database_connection")
def test_db_check_returns_unavailable_when_not_connected(
    mock_database_connection,
):
    connection = Mock()
    connection.is_connected.return_value = False
    mock_database_connection.return_value = connection

    response = app.app.test_client().get("/db-check")

    assert response.status_code == 503
    assert response.json == {
        "status": "error",
        "message": "MySQL connection failed",
    }
    connection.cursor.assert_not_called()
    connection.close.assert_not_called()


@patch("app.database_connection", side_effect=Error("connection refused"))
def test_db_check_returns_unavailable_when_connection_raises(
    mock_database_connection,
):
    response = app.app.test_client().get("/db-check")

    assert response.status_code == 503
    assert response.json == {
        "status": "error",
        "message": "Unable to connect to MySQL",
    }
