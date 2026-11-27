# Portfolio fixes: responsiveness + light/dark mode

Copy each file over the one at the same path in your repo, then commit and push.

## Light mode
- `about.css`, `skills.css`, `projects.css`, `contact.css`: the About, Stats, Skills, Projects and Contact sections had a hard-coded dark background (`rgba(18,19,23,0.68)`), so in light mode they rendered as grey bands with unreadable text. They now use a new `--section-bg` variable.
- `base.css`: `--section-bg` is defined for both themes.
- `templates/base.html`: a small inline script applies the saved theme before the page paints, so light-mode visitors no longer get a dark flash on load.
- `templates/base.html` + `script.js`: the `theme-color` meta (the phone browser bar colour) now matches the active theme instead of a fixed blue `#2563EB`.
- `script.js`: `localStorage` calls are wrapped in try/catch so the toggle still works in private browsing.

## Responsiveness
- `base.css`: the closed mobile menu sat off-screen with `right: -100%`, which made the page twice as wide as the screen on phones (at 390px wide the page measured 780px), so it could pan sideways. The menu now slides with `transform` + `visibility`, and `html` has `overflow-x: clip`.
- `effects.js` + `effects.css`: the animated section headings wrapped every letter in its own inline-block with non-breaking spaces, so on phones words broke mid-word ("Building Digital S / olutions"). Letters are now grouped per word, so lines only break between words.

## Not changed (worth a look)
- `static/css/navbar.css` is never loaded by `base.html`, and it references undefined variables (`--accent-cyan`, `--primary`). Safe to delete.
- The hero image is your logo, but its alt text is your name.
- "View on GitHub" on two projects links to your profile, not the repo.
