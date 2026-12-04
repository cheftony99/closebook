# CloseBook

Monthly close portal for CPA firms and their business clients.

| Folder | Site | Cloudflare Worker |
|---|---|---|
| `site/` | closebookhq.com (sales page) | tight-hall-075e |
| `app/`  | app.closebookhq.com (demo portal) | withered-frog-e8f5 |

Each folder deploys automatically when `main` changes (Cloudflare Workers Builds, root directory set to the folder, deploy command `npx wrangler deploy`).

Last deploy test: 2026-12-04
