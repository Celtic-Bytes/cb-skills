# Prototype Stack — What to Use and What to Avoid

The stack for a throwaway prototype: show the relevant UI and behavior with no setup for the reviewer.

## The Default Stack

- **Plain HTML, CSS, and JavaScript**: use one page for a focused comparison. Add pages and shared styles or data only as the flow needs them.
- **Tailwind via CDN** when it matches the project's styling approach and speeds up the demo: `<script src="https://cdn.tailwindcss.com"></script>`. No install, no config file, no build.
- **Fonts and icons from a CDN** (for example a system font stack or a Google Fonts link, an icon sprite or a small inline SVG set) when they improve the look; keep it to one source of each.

This stack is free, has no dependencies to install, and the agent can create, edit, and recreate it in seconds. That speed is the point of a prototype.

## React From a CDN (only when the project uses React)

When the surrounding project uses React, use a CDN build if React helps reproduce the interactions under review. Plain HTML is enough for simple visual comparisons.

- Load React and ReactDOM from a CDN, with Babel standalone if using JSX. Keep the demo usable without installing packages or running a bundler.

## What to Avoid in a Prototype

- **Build tools** (Vite, webpack, Next.js, SvelteKit, a full framework scaffold): a build step turns a seconds-long iteration into a minutes-long one and adds config the prototype does not need.
- **A package manager**: `npm install` for a prototype is friction, not progress.
- **A backend**: use representative fixtures and simulate the visible effects of writes, authentication, and network operations. Serve the result with a static file server.
- **New production infrastructure**: borrow existing tokens and component behavior without setting up a component library or test suite for a disposable demo.

## Serving and Viewing

Start the lightest available static server as a background process and serve only the demo directory. For example, from the project root, use [Python's static HTTP server](https://docs.python.org/3/library/http.server.html#command-line-interface):

```sh
python3 -m http.server 8765 --bind 127.0.0.1 --directory prototype
```

Use the actual demo directory and a free port. For a local workspace, the example opens at `http://127.0.0.1:8765/`. In a remote workspace, use the harness's port forwarding or preview feature to provide a URL reachable from the user's browser.

### Checking the Rendered Preview

- Open the served URLs in a browser when available. Confirm that styles are applied, images display, and scripts, modules, and data load as needed. Try the controls the user will use. Check the browser's network and console for failed requests or errors that affect the demo.
- If no browser tool is available, check the page and its required resources over HTTP, including any module imports or data fetched at runtime. Confirm that each returns the expected content type and body rather than an error page or an HTML fallback. State that visual rendering has not been verified.
- An HTTP 200 response for the entry page alone is insufficient. Fix missing assets, broken paths, or server configuration before handoff. If the environment blocks serving or verification, report the exact blocker. Always use an HTTP(S) preview; opening the HTML directly via `file://` is not a fallback.

### Sharing the Preview

Give the verified absolute `http://` or `https://` URL, including its port, path, and query when applicable. Put the same URL in a Markdown link and in inline code so the user can copy it even if their client cannot open links. Keep the instruction to one short line in the user's language:

> [Open preview](http://127.0.0.1:8765/) · If clicking fails, paste `http://127.0.0.1:8765/` into your browser.

Use the real URL, not a file path, a relative route, or a remote machine's loopback address. If there is no reachable URL, state the blocker and give the shortest manual steps that can work, such as the exact port-forward or local server command and the URL to paste afterward.

## Honest Limits

A static prototype cannot show: real data behavior, performance under load, actual authentication, or server-side logic. Build the closest static approximation of those (for example a loading state that resolves after a timeout) and say plainly what the prototype does not demonstrate.
