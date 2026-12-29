# Clare Wilson portfolio

A static portfolio built with HTML, CSS and a small amount of JavaScript. There is no build step, package manager or dependency installation.

## Preview locally

Open `index.html` directly in a browser, or start a local server from the repository root:

```sh
python3 -m http.server 8000
```

Visit <http://localhost:8000>. Stop the server with `Ctrl+C`.

Keep the HTML pages together at the repository root, with `assets/` and `scripts/` in place. The pages use relative links, so this structure works both locally and on static hosting.

## Site map

| Page or file | Purpose |
| --- | --- |
| `index.html` | Homepage introduction, personal story, team feedback, work history and contact |
| `selected-work.html` | Case-study overview and links to the four detailed studies |
| `how-i-work.html` | Working approach, design-community leadership and AI in personal practice |
| `debt-overview.html` | ClearScore Total Debt Overview case study |
| `payments-refunds.html` | Booking.com payments and refunds case study |
| `caisey-voice.html` | Caisey tone evaluation, prompt work and UK user research |
| `caisey-knowledge.html` | Caisey knowledge sources, content curation and collaboration with engineering |
| `assets/styles.css` | Shared colours, typography, layouts, responsive rules and print styles |
| `assets/main.js` | Optional print and save-as-PDF buttons on case-study pages |
| `assets/favicon.svg` | Site favicon |
| `assets/tdo-handover.png` | Total Debt Overview case-study image |
| `scripts/check_site.py` | Dependency-free checks for page structure and local links |
| `EDITING.md` | Practical editing notes and content-specific reminders |

## How the pages connect

- The homepage links to the **Selected work** page and the **How I work** page.
- `selected-work.html` is the case-study hub. Its cards link to the four case-study pages.
- The two Caisey studies are grouped under **Shaping useful AI experiences** in the section with `id="ai-work"`. They link back to that group and to each other.
- The navigation on every page links to Selected Work, How I work and the contact section on the homepage.

The case studies are separate HTML files at the repository root, not nested folders. Their parent/child relationship is maintained by links and section anchors.

## Make and check changes

Edit page content in the relevant HTML file and presentation in `assets/styles.css`. Navigation is repeated in each page, so update the relevant links across the pages when changing navigation labels or destinations.

Run the site checker from the repository root:

```sh
python3 scripts/check_site.py
```

It checks each root-level HTML page for its main heading, landmarks and required metadata, and checks local file links, section anchors and image descriptions/dimensions. It does not replace a browser review. After a change, also check the page at a narrow viewport, try keyboard navigation, and test printing a case study if its print layout was affected.

See `EDITING.md` for step-by-step editing guidance and reminders about draft research content.

## Publishing

If you use GitHub Pages, configure **Settings → Pages** to deploy from the desired branch and the repository root (`/(root)`). GitHub will show the published address when deployment is ready.

The HTML pages currently include:

```html
<meta name="robots" content="noindex, nofollow">
```

This asks search engines not to index the pages; it does not restrict access or make a published site private. Remove it from each HTML page only when you are ready for search engines to index the portfolio. Check GitHub Pages visibility and repository settings separately before publishing.
