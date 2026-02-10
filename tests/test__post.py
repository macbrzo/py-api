from http import HTTPStatus
import logging

import pytest

from models.post import PostPayload, PostResponse


def test__success__new_post(post_service):
    """
    T01 Create a new Post
    || Test Scenario ||
    | 1. Prepare Post Payload |
    | 2. Create new Post |
    | 3. Verify the response status code is 201 |
    | 4. Verify response body match expected by loading to pydantic model |
    | 5. Verify send data match created data |
    | 6. Verify created Post id equals 101
    """
    logging.info("1. Prepare Post Payload")
    payload = PostPayload(
        title="Lorem ipsum",
        body="Lorem Ipsum is simply dummy text of the printing and typesetting industry.",
        user_id=1,
    )

    logging.info("2. Create new Post")
    response = post_service.create_post(payload=payload)

    logging.info("3. Verify the response status code is 201")
    assert response.status_code == HTTPStatus.CREATED, (
        f"Expected 201, actual {response.status_code}"
    )

    logging.info("4. Verify response body match expected by loading to pydantic model")
    response_data = PostResponse.model_validate(response.json())
    sent_data = payload.model_dump()

    logging.info("5. Verify sent data match received data")
    assert sent_data == response_data.model_dump(exclude={"id"}), (
        f"Data mismatch! Sent: {sent_data}, Received: {response_data}"
    )

    logging.info("6. Verify created Post id equals 101")
    assert response_data.id == 101, (
        f"JSONPlaceholder should return ID 101 for new posts, actual {response_data.id}"
    )
    # NOTE: I would check if data was really created by geting post by id, becasue this is fake api
    # NOTE: resource will not be really updated on the server but it will be faked as if.
    # NOTE: https://jsonplaceholder.typicode.com/guide/


def test__success__get_post(post_service):
    """
    T02 Get Post by ID
    || Test Scenario ||
    | 1. Request Post by ID |
    | 2. Verify response status code is 200 |
    | 3. Verify response body match expected model |
    | 4. Verify returned ID matches requested ID |
    """
    post_id = 1
    logging.info(f"1. Request Post by ID: {post_id}")
    response = post_service.get_post(post_id=post_id)

    logging.info("2. Verify response status code is 200")
    assert response.status_code == HTTPStatus.OK, f"Expected 200, actual {response.status_code}"

    logging.info("3. Verify response body match expected model")
    post = PostResponse.model_validate(response.json())

    logging.info("4. Verify returned ID matches requested ID")
    assert post.id == post_id, f"Expected post ID {post_id}, actual {post.id}"


@pytest.mark.parametrize("user_id", [1, 2])
def test__success__filter_posts_by_user(post_service, user_id):
    """
    T03 Filter Posts by User
    || Test Scenario ||
    | 1. Request Posts filtered by User ID |
    | 2. Verify response status code is 200 |
    | 3. Verify response body is a list |
    | 4. Verify all posts belong to the specified User ID |
    """
    logging.info(f"1. Request Posts filtered by User ID: {user_id}")
    response = post_service.get_posts(user_id=user_id)

    logging.info("2. Verify response status code is 200")
    assert response.status_code == HTTPStatus.OK, f"Expected 200, actual {response.status_code}"

    logging.info("3. Verify response body is a list")
    posts_data = response.json()
    assert isinstance(posts_data, list), "Expected response to be a list"
    assert len(posts_data) > 0, "Expected non-empty list of posts"

    logging.info(f"4. Verify all posts belong to the specified User ID: {user_id}")
    for post_data in posts_data:
        post = PostResponse.model_validate(post_data)
        assert post.user_id == user_id, f"Expected user_id {user_id}, actual {post.user_id}"


@pytest.mark.parametrize("invalid_id", [99999, 0])
def test__failure__get_post_not_found(post_service, invalid_id):
    """
    T04 Get not existing Post
    || Test Scenario ||
    | 1. Request Post by not existing ID |
    | 2. Verify response status code is 404 |
    | 3. Verify response body is empty |
    """
    logging.info(f"1. Request Post by not existing ID: {invalid_id}")
    response = post_service.get_post(post_id=invalid_id)

    logging.info("2. Verify response status code is 404")
    assert response.status_code == HTTPStatus.NOT_FOUND, (
        f"Expected 404, actual {response.status_code}"
    )

    logging.info("3. Verify response body is empty")
    assert response.json() == {}, f"Expected empty JSON, actual {response.json()}"
