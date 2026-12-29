# Maintaining this portfolio

Make one small change at a time. Preview it, then use a commit message that explains the change.

## 1. Change a sentence

Open `index.html` and find the paragraph below the main heading. Edit the words between `<p class="lead">` and `</p>`. Leave those tags in place.

Save the file and refresh your browser.

Suggested commit message: `Clarify homepage introduction`.

## 2. Change the accent colour

Open `assets/styles.css`. Near the top, change `--accent`. Check small labels and keyboard focus against their backgrounds for readability.

The variables beginning with `--` are reused across the site, so you can change the system from one place.

## 3. Add your preferred contact method

In `index.html`, find the section with `id="contact"`. Replace or supplement the GitHub link with your preferred contact URL.

For email, the link format is `href="mailto:your-address"`. Use an address you are comfortable making public. If you change the destination, also change the link text so visitors know what it does.

## 4. Replace or add an image

Put the image into `assets` with a descriptive name, such as `chatbot-response-example.png`.

Use an image element with a short description:

```html
<img src="assets/chatbot-response-example.png"
     alt="A concise description of what this example demonstrates."
     width="1200"
     height="800"
     loading="lazy">
```

Use the real pixel width and height. Add a visible caption that explains your decision and contribution. Include only work you can share, and identify illustrative reconstructions.

## 5. Update the draft research findings

In `caisey-voice.html`, the UK findings are labelled as draft. Once the report is reviewed, update the **Current research** summary, the research status note, the synthesis caption and the final reflection so that they agree.

Keep the sample and study limits visible. Confirm the arm definitions and reminder capability before making final claims, and describe adopted recommendations only when a decision has been made.

The `how-i-work.html` page describes content standards, Plain Numbers work and design critique. Keep the image captions and notes clear about which design was a concept and what subsequently shipped.

The homepage’s personal story, team feedback, work history and contact details are in `index.html`. The **More about how I lead** link leads to `how-i-work.html`.

## 6. Keep the AI section connected

The Selected work page is `selected-work.html`. Its cards link to the individual case-study pages. The two Caisey studies are grouped in the section with `id="ai-work"`; each study links back to that group and to the other study.

Keep the contributions distinct when editing: voice rules and the tone evaluator are hands-on work; the knowledge study describes an expert stakeholder role alongside engineering’s retrieval and evaluation systems.

## 7. Make a change through GitHub

Open a file in the repository, choose the pencil/edit control, make a small edit, preview it and commit. If Pages is configured to publish from that branch, the change will be included in its next deployment.

For larger changes, use a branch so you can review the changes before merging them into the published branch.

## Talking about the code

You can explain:

- HTML provides the content and meaning.
- CSS controls shared presentation and layout.
- The site uses HTML and CSS only; no JavaScript or build step is required.
- Relative links make this small site portable.
- Media queries adapt the layout to the available width and print.
- Git records changes, making edits reviewable and reversible.

