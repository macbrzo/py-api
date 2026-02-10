from http import HTTPStatus
import logging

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
    assert (
        response.status_code == HTTPStatus.CREATED
    ), f"Expected 201, actual {response.status_code}"

    logging.info("4. Verify response body match expected by loading to pydantic model")
    response_data = PostResponse.model_validate(response.json())
    sent_data = payload.model_dump()

    logging.info("5. Verify sent data match received data")
    assert sent_data == response_data.model_dump(
        exclude={"id"}
    ), f"Data mismatch! Sent: {sent_data}, Received: {response_data}"

    logging.info("6. Verify created Post id equals 101")
    assert (
        response_data.id == 101
    ), f"JSONPlaceholder should return ID 101 for new posts, actual {response_data.id}"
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
