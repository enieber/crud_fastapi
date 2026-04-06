from http import HTTPStatus


def test_read_root_should_return_hello_world(client):
    response = client.get('/')

    assert response.json() == {'message': 'Hello World!'}
    assert response.status_code == HTTPStatus.OK


def test_create_user_return_user(client):
    response = client.post(
        '/users',
        json={
            'username': 'Alice',
            'email': 'alice@test.com',
            'password': 'secret',
        },
    )

    assert response.json() == {
        'username': 'Alice',
        'email': 'alice@test.com',
        'id': 1,
    }
    assert response.status_code == HTTPStatus.CREATED


def test_read_user(client):
    response = client.get('/users/1')

    assert response.status_code == HTTPStatus.OK
    assert response.json() == {
        'username': 'Alice',
        'email': 'alice@test.com',
        'id': 1,
    }


def test_read_users(client):
    response = client.get('/users')

    assert response.status_code == HTTPStatus.OK
    assert response.json() == {
        'users': [{'username': 'Alice', 'email': 'alice@test.com', 'id': 1}]
    }


def test_update_user(client):
    response = client.put(
        '/users/1',
        json={
            'username': 'Alice 1',
            'email': 'alice@test.com',
            'password': 'secret',
        },
    )

    assert response.status_code == HTTPStatus.OK
    assert response.json() == {
        'username': 'Alice 1',
        'email': 'alice@test.com',
        'id': 1,
    }


def test_update_user_should_return_error_when_not_found_id(client):
    response = client.put(
        '/users/-2',
        json={
            'username': 'Alice 1',
            'email': 'alice@test.com',
            'password': 'secret',
        },
    )

    assert response.status_code == HTTPStatus.NOT_FOUND
    assert response.json() == {'detail': 'Usuario não encontrado'}


def test_delete_user(client):
    response = client.delete('/users/1')
    assert response.status_code == HTTPStatus.OK
    assert response.json() == {
        'id': 1,
        'detail': 'Usuario deletado com sucesso',
    }


def test_delete_user_should_return_error_when_not_found_id(client):
    response = client.delete('/users/-2')

    assert response.status_code == HTTPStatus.NOT_FOUND
    assert response.json() == {'detail': 'Usuario não encontrado'}


def test_get_user_should_return_error_when_not_found_id(client):
    response = client.get('/users/-2')

    assert response.status_code == HTTPStatus.NOT_FOUND
    assert response.json() == {'detail': 'Usuario não encontrado'}
