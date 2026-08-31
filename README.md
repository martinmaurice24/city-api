# City API using design first approach

## Setup

```bash
uv init
uv venv
source .venv/bin/activate
git init
```

## Schema definition

I use claude code to generate a draft of my open-api shema some point are important to thing ahead.

- Open api version
- Licence
- Servers
- Endpoints
- Errors objects
- Params
- Securities

This must be easy as you should have figure it out at system design phase.

### Linting

I'm using redocly to lint and validate my schema definition

```bash
npx @redocly/cli@latest lint openapi/openapi.yaml
```

### Docs generation

I'm using redocly to generate the documentation also

```bash
# doc: https://redocly.com/docs/redoc
npx @redocly/cli@latest build-docs openapi/openapi.yaml --output="public/api-doc.html"
````

### Install fastAPI

I have installed fastAPI and used claude to derive endpoints from openapi spec.
I still need to review the output and define my style.
Wondering if there is any tool that gen fastAPI from openapi

```toml
# by adding this in your toml file, fast api become aware of entrypoint
# from src.server.main import app
[tool.fastapi]
entrypoint = "src.server.main:app"
```

### Generate dto

datamodel-cogen tool come in handy to generate pydantic model from openapi spec
doc: <https://datamodel-code-generator.koxudaxi.dev/openapi/>

```bash
datamodel-codegen --input openapi/openapi.yaml --input-file-type openapi --output src/server/dto.py
```

```toml
# by adding this config and then running the cmd datamodel-codegen
# will be translated to datamodel-codegen --input openapi/openapi.yaml --input-file-type openapi --output src/server/dto.py
[tool.datamodel-codegen]
input = "openapi/openapi.yaml"
output = "src/server/dto.py"
input-file-type = "openapi"
```

## Questions

### How to split openapi spec into multiple files

[Check this solution](https://openapispec.com/docs/how/how-can-openapi-specifications-be-split-across-multiple-files/)

## CI/CD

Here is a list of starter [workflows](https://github.com/actions/starter-workflows/tree/main), it is recommanded to use them as starting point to build upon.

I will use github action to automate tasks like:

- Install the app dependancies
- Run the linter (Ruff)
- Run unit tests
- Run integration tests
- Validate open api spec file (redocly)
- Tests the new spec using schemathesis against the live api (redocly)
- Push the new version of the spec into the registry
- Generate the api documentation (redocly)
- Update the online doc

> [!NOTE]
> The url specified inside your spec file under the server section will be used
> by default as the api url by schemathesis unless you override it (This is my observations so far).

### How to Run GitHub Actions Locally [discover more](https://nektosact.com/usage/index.html?highlight=configur#configuration-file)

`You should pass GITHUB_TOKEN as secret, act -s GITHUB_TOKEN=[insert token or leave blank for secure input]`

1- Install Docker because it will be used to emulate github host runners.
2- Install act using the command `brew install act` on mac.
3- Make sure you have valid workflow(s) in .github/workflows dir.
4- If your workflow have secrets add them in a .secrets file in the root dir.
5- Run `act` to execute your worklflow(s).
