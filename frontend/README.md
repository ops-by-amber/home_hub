# HomeHub frontend

React and TypeScript dashboard scaffold built with Vite. It reads health and placeholder dashboard sections from the local FastAPI server at `http://127.0.0.1:8000`.

From this directory:

```bash
npm ci
npm run dev -- --host 127.0.0.1
npm run lint
npm run build
```

See the [project README](../README.md) for starting the backend. The dashboard is an early prototype with placeholder data; the planned integrations are not yet implemented.
