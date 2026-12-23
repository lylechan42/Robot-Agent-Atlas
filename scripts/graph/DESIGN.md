# Robot Agent Atlas interface

The map, library and journal are three views of one research collection. A reader should be able to leave a filtered map, inspect a result, read its supporting note and return to the same map.

## Shared contract

- [app.html](app.html) contains the header, navigation, language link and search fields. The build resolves pairs such as `[[Map|图谱]]` in the shell and illustration. [en.html](en.html) and [zh.html](zh.html) hold the longer method and coverage text.
- [base.css](base.css) owns typography, responsive breakpoints, surfaces, colors and common controls. Use `--ac` for actions and selections, `--tint` for their backgrounds, `--fg` and `--sub` for text, and `--line` for separators. The logo, active navigation, reader charts and article links share the graphite accent (`#303744` in light mode and `#D0D6E2` in dark mode).
- The community colors in [graph.js](graph.js) identify research groups. Keep their mapping consistent across themes, languages, nodes and legends.
- Use the same `.workspace`, `.side-panel`, `.rail-title` and `.side-row` patterns across views. Below 791 CSS pixels, prioritize the active content and provide access to its index or filters. Below 591 pixels the search field takes the full width beneath the navigation.
- [interface.js](interface.js) manages the address, browser history and language changes. Preserve stable paper IDs, map filters and the selected journal key. Keep search local. Use native controls, visible keyboard focus, localized labels and text alternatives for meaningful graphics.

## View behavior

- [graph.js](graph.js) uses the stored clusters and connections. Its default layout separates dense groups for readability. The original layout control returns to the saved positions. The number of communities varies by snapshot. Size the overview from the current groups and account for associated sources separately. Never infer a new citation from distance on the screen.
- [library.js](library.js) uses the same reviews as the map. A paper opens with its overview and links to evidence, connected work and the corresponding map node. The paper list includes graded research only.
- [journal.js](journal.js) displays the index and articles built by [journal.py](journal.py). The journal uses the same typography as the reader, with a larger headline for the lead story.

## Add a field note

Create matching English and Chinese Markdown files in the dated update folder. Add a row to [journal.json](journal.json) with the path relative to `updates/` without a file extension or language suffix, the main node ID and a short topic name. Place the lead story first, two supporting stories next and older notes in date order. The optional localized arrays supply a shorter title and a cover description. Keep the featured illustration relevant to the lead story.

For a quantitative comparison, record the shared values, units, scale and both sets of labels in the same row. Check the numbers against the dated source and identify the comparison conditions. The build embeds headings, paragraphs, links, bold text, code, bullet lists and tables. The graph, reader and journal work without network requests. Links to local audit inputs and scripts use their repository paths.

## Verify the result

Run the [build and browser checks](../../README.md#build-and-verify). The navigation test compares the position and style of shared controls between views. It saves desktop, mobile and dark theme screenshots in a temporary directory. Inspect both languages before replacing the README previews.
