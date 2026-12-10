# ThursdayMorn

A demo repository containing the TVMaze explorer and the existing sales analysis project.

## TVMaze explorer

The root `index.html` is a responsive browser app for searching TVMaze titles. It shows show ratings, schedules, runtimes, episode guides, and a local watchlist. The app also includes mood-based discovery and the selected country’s evening schedule.

### Run it

No build step or package installation is required. Open `index.html` in a modern browser with an internet connection. Keep `config.js` beside `index.html`; the app uses it for TVMaze API and display defaults.

### Configuration

Edit `config.js` to change:

- `apiBase`: TVMaze API base URL.
- `defaultScheduleCountry`: country code used for the initial schedule.
- `spotlightQueries`: titles used to choose the featured pick.
- `ratingThresholds`: ascending minimum-rating choices for the Browse filter; the first value is the strict baseline and must be `3`.

Search history and watchlist status are stored in the browser’s local storage and do not sync between devices. Schedule times are shown as listed by TVMaze for the selected country. TVMaze primarily catalogs TV programs, so movie entries may be limited.

Search results show English-language titles with a TVMaze average rating greater than 3; unrated titles are excluded. The Minimum rating filter choices come from `ratingThresholds` in `config.js` (default: above 3, 5+, 7+, or 9+). The filter applies to the Browse titles list and watchlist. Unrated titles are also excluded from the schedule and featured pick, which are not affected by the selected minimum rating. TVMaze primarily catalogs TV programs and does not reliably distinguish movies from other titles.

API requests time out after 12 seconds. The app reports network, HTTP, rate-limit, timeout, and unreadable-response errors, with retry actions for search, title details, the spotlight pick, and schedule.

## Other project

`sales analysis/` contains the repository’s sales data and analysis script.

`TVMaze/` is a copy of the standalone TVMaze app directory. The repository-root app uses `config.js` for its settings.
