# Build - Find The Bottleneck

IDEA lesson, so the build is two reusable assets:

- **index.html** - Bottleneck Finder. Double-click to open in any browser (works offline, nothing is sent anywhere). Type in your stage counts; it shows the conversion between each stage and highlights the first stage that's blocking you, with what to do next. Numbers are saved in your browser (localStorage) so next week you can compare.
- **bottleneck-checklist.md** - the 5-minute weekly paper version of the same check.

The thresholds (50 leads, 50 messages, ~4% reply rate, ~30% reply→call, ~20% call→yes) are beginner rules of thumb, not from the lesson. Edit the `RULES` array at the top of the script in index.html to match your own data.
