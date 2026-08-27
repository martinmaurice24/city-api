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
