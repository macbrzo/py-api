## Py-api
[![Code Quality (Lint & Format)](https://github.com/macbrzo/py-api/actions/workflows/code_quality.yml/badge.svg)](https://github.com/macbrzo/py-api/actions/workflows/code_quality.yml)

### Test Cases

| ID | Test Case Name | Objective | Steps | Expected Result |
|---|---|---|---|---|
| T01 | Create a New Post | Verify creation flow and API response contract. | 1. Send PostPayload<br>2. Check status 201<br>3. Validate schema<br>4. Compare sent vs received data | Post "created" with ID 101; data matches payload exactly. |
| T02 | Get Post by ID | Verify retrieval of a specific resource. | 1. GET post by ID 1<br>2. Check status 200<br>3. Validate schema | Response contains the correct Post object for ID 1. |
| T03 | Filter Posts by User | Verify query parameter filtering logic. | 1. GET posts with userId filter<br>2. Check status 200<br>3. Iterate through list | Every post in the returned list belongs to requested User ID. |
| T04 | Get not existing Post | Verify error handling for invalid IDs. | 1. GET post with ID 0 or 99999<br>2. Check status 404 | API returns 404 Not Found and an empty JSON body. |

### Validation Strategy

1. HTTP Protocol Validation

- The Check: assert response.status_code == HTTPStatus.OK
- Purpose: Confirms the "handshake." It ensures the server reached the expected state (e.g., 201 Created) before we waste time checking the data.

2. Structural Integrity

- The Check: PostResponse.model_validate(response.json())

- Purpose: Validates the Data Contract. It catches structural changes, such as a field name changing from userId to user_id, or a number suddenly being returned as a string. If the schema is broken, the test fails here.

3. Data Logic & Model Comparison

- The Check: payload.model_dump() == response_data.model_dump(exclude={'id'})

- Purpose: Verifies Data. By using .model_dump(), we perform a deep comparison between what we sent and what the server returned.

4. Boundary & Parameter Testing

- The Check: @pytest.mark.parametrize

- Purpose: Testing invalid boundaries IDs like 0 or 99999 to ensure the API handles not existing resources with a clean 404 rather than a crash.

### Installation

1. Clone the repository

```bash
git clone https://github.com/macbrzo/py-api
cd py-api
```

2. Install everything (including Dev tools)
The uv sync command will automatically create a virtual environment and install all dependencies listed in pyproject.toml.

```bash
uv sync
```

### Running Tests
All commands are prefixed with uv run to ensure they use the project's environment.

#### Run with on device emulation with browser visible:

```bash
uv run pytest
```
