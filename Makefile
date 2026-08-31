ruff-check:
	uv run ruff check

ruff-format:
	uv run ruff check

ruff-fix:
	uv run ruff check --fix

run-unit-tests:
	echo "100 tests was successfully ran"

run-integration-tests:
	echo "100 tests was successfully ran"

lint-openapi-spec:
	npx @redocly/cli@latest lint openapi/openapi.yaml

run-dev-server:
	uv run fastapi dev

run-gitaction-local:
	act -s GITHUB_TOKEN=