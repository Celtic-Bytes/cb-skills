# Prototype Stack — What to Use and What to Avoid

The stack for a throwaway prototype: the fastest thing that looks and behaves like the real thing, with zero setup.

## The Default Stack

- **Plain HTML, CSS, and JavaScript**: one page per screen, a shared stylesheet, a small sample-data script. Every file opens directly in a browser.
- **Tailwind via CDN** when it speeds up the styling: `<script src="https://cdn.tailwindcss.com"></script>` in the head of each page. No install, no config file, no build.
- **Fonts and icons from a CDN** (for example a system font stack or a Google Fonts link, an icon sprite or a small inline SVG set) when they improve the look; keep it to one source of each.

This stack is free, has no dependencies to install, and the agent can create, edit, and recreate it in seconds. That speed is the point of a prototype.

## React From a CDN (only when the project uses React)

When the surrounding project is a React application, build the prototype with React so it feels close to the final code:

- Load React and ReactDOM from a CDN and Babel standalone for JSX, all in a single HTML page per screen.
- Keep each screen in its own file; share components and sample data in one script that each page loads.
- This is still zero-setup: the files open directly, there is no bundler.

Do not reach for React CDN in a project that is not React; plain HTML is simpler and closer to the final code there.

## What to Avoid in a Prototype

- **Build tools** (Vite, webpack, Next.js, SvelteKit, a full framework scaffold): a build step turns a seconds-long iteration into a minutes-long one and adds config the prototype does not need.
- **A package manager**: `npm install` for a prototype is friction, not progress.
- **A backend**: no server, no database, no authentication; everything is static sample data in a script.
- **Production patterns**: no design-token systems, no component library setup, no testing. The prototype dies when the real app is built.

## Serving and Viewing

- Simplest: open the entry page directly in the browser.
- When the pages need to fetch local files or use relative paths cleanly, serve the folder: `python3 -m http.server` from the prototype folder, or any static file server the harness has.
- When the harness has a browser or screenshot tool, capture each screen and show it to the user; that is the fastest review loop.

## Honest Limits

A static prototype cannot show: real data behavior, performance under load, actual authentication, or server-side logic. Build the closest static approximation of those (for example a loading state that resolves after a timeout) and say plainly what the prototype does not demonstrate.
