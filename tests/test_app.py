from http import HTTPStatus

from fast_pedante.schemas import UserPublic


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


def test_read_users(client):
    response = client.get('/users')

    assert response.status_code == HTTPStatus.OK
    assert response.json() == {'users': []}


def test_read_users_with_data(client, user):
    response = client.get('/users')
    user_schema = UserPublic.model_validate(user).model_dump()
    assert response.status_code == HTTPStatus.OK
    assert response.json() == {'users': [user_schema]}


def test_read_user(client, user):
    response = client.get('/users/1')

    assert response.status_code == HTTPStatus.OK
    assert response.json() == {
        'id': 1,
        'username': 'Test',
        'email': 'test@test.com',
    }


def test_update_user(client, user):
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


def test_update_user_should_return_error_when_has_another_username(
    client, user
):
    client.post(
        '/users',
        json={
            'username': 'Alice',
            'email': 'alice@test.com',
            'password': 'secret',
        },
    )
    response = client.put(
        f'/users/{user.id}',
        json={
            'username': 'Alice',
            'email': 'test@test.com',
            'password': 'secret',
        },
    )

    assert response.status_code == HTTPStatus.CONFLICT
    assert response.json() == {'detail': 'Email or username has exist'}


def test_update_user_should_return_error_when_has_another_email(client, user):
    client.post(
        '/users',
        json={
            'username': 'Alice',
            'email': 'alice@test.com',
            'password': 'secret',
        },
    )
    response = client.put(
        f'/users/{user.id}',
        json={
            'username': 'Test',
            'email': 'alice@test.com',
            'password': 'secret',
        },
    )

    assert response.status_code == HTTPStatus.CONFLICT
    assert response.json() == {'detail': 'Email or username has exist'}


def test_delete_user(client, user):
    response = client.delete('/users/1')
    assert response.status_code == HTTPStatus.OK
    assert response.json() == {
        'id': 1,
        'detail': 'Usuario deletado com sucesso',
    }


def test_delete_user_should_return_error_when_not_found_id(client, user):
    response = client.delete('/users/-2')

    assert response.status_code == HTTPStatus.NOT_FOUND
    assert response.json() == {'detail': 'Usuario não encontrado'}


def test_get_user_should_return_error_when_not_found_id(client, user):
    response = client.get('/users/-2')

    assert response.status_code == HTTPStatus.NOT_FOUND
    assert response.json() == {'detail': 'Usuario não encontrado'}


def test_create_user_should_return_error_when_not_found_has_email(
    client, user
):
    response = client.post(
        '/users/',
        json={
            'username': 'Alice 1',
            'email': 'test@test.com',
            'password': 'secret',
        },
    )

    assert response.status_code == HTTPStatus.BAD_REQUEST
    assert response.json() == {'detail': 'User not can be created'}


def test_create_user_should_return_error_when_not_found_has_username(
    client, user
):
    response = client.post(
        '/users/',
        json={
            'username': 'Test',
            'email': 'alice@test.com',
            'password': 'secret',
        },
    )

    assert response.status_code == HTTPStatus.BAD_REQUEST
    assert response.json() == {'detail': 'User not can be created'}
