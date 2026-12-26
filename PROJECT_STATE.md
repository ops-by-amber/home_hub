# HomeHub Project State

## Current Milestone

Pre-alpha application scaffold implemented: React/TypeScript/Vite frontend, FastAPI backend, SQLite schema version 1 and six placeholder dashboard sections.

Current work is baseline stabilization and reproducible setup, not expanding planned integrations. The maintenance baseline is merged into main.

---

## Repository Status

- GitHub repository created.
- Local repository cloned.
- Git configured.
- VS Code configured.
- Commit/push workflow confirmed working.
- Project state tracking file created.
- Core documentation completed.
- ADR documentation completed for initial architecture decisions.

---

## Current Branch

```text
main
```

---

## Completed Documents

The following documents have been completed:

- `README.md`
- `docs/Vision.md`
- `docs/PRD.md`
- `docs/Architecture.md`
- `docs/Development_Principles.md`
- `docs/Plugin_Specification.md`
- `docs/Database_Schema.md`
- `docs/API_Integrations.md`
- `docs/UI_Guidelines.md`
- `docs/Security.md`
- `docs/README.md`
- `docs/Future_Features.md`
- `docs/adr/ADR-001-local-first-architecture.md`
- `docs/adr/ADR-002-plugin-based-system.md`
- `docs/adr/ADR-003-accessibility-first-design.md`
- `docs/adr/ADR-004-local-database-choice.md`
- `docs/adr/ADR-005-api-integration-boundaries.md`

---

## Documents Still To Write

None for the initial documentation milestone.

Additional documents may be created later if needed.

Possible future documentation:

- `docs/Setup.md`
- `docs/Testing.md`
- `docs/Backup_Strategy.md`
- `docs/Contributing.md`
- `docs/Roadmap.md`
- Additional ADRs as new major decisions are made

---

## Known Decisions

### Product Direction

HomeHub is a local-first, plugin-based personal productivity dashboard.

It is intended to run first on Ubuntu, with possible future support for Windows and macOS.

HomeHub should function as a daily household operating dashboard rather than a generic productivity app.

---

### Core Priorities

HomeHub must be:

- Local-first
- Privacy-first
- Accessibility-first
- Plugin-first
- AI-friendly for future development
- Suitable for long-term maintainability
- Practical for real daily household use

---

### Project Standards

HomeHub should be treated as a professional software project.

Development expectations:

- Production-quality architecture
- Clear documentation
- Clean Git history
- One logical commit per completed document or feature
- Clear separation between core system and plugins
- Minimal unnecessary complexity
- No hidden cloud dependency for core functionality
- Plain-language documentation wherever possible
- Consistent file naming and structure

---

### Architecture Direction

HomeHub will use a local-first architecture.

Core app data should be stored locally by default.

External services may be used only as optional integrations.

The app should remain useful offline.

Relevant ADR:

```text
docs/adr/ADR-001-local-first-architecture.md
```

---

### Plugin Direction

HomeHub will use a plugin-based architecture.

The core application should provide shared infrastructure.

Feature-specific functionality should live in plugins whenever practical.

Relevant ADR:

```text
docs/adr/ADR-002-plugin-based-system.md
```

---

### Accessibility Direction

Accessibility is a core requirement from the beginning.

HomeHub should support:

- Keyboard navigation
- Screen-reader compatibility
- Low cognitive load
- Dyslexia-friendly readability
- ADHD-friendly task initiation
- Clear focus states
- No information conveyed by colour alone
- Future support for larger text and reduced motion

Relevant ADR:

```text
docs/adr/ADR-003-accessibility-first-design.md
```

---

### Database Direction

HomeHub will use a local database.

SQLite is implemented in the initial backend scaffold. Schema versioning and backup/recovery still need production-quality design.

Relevant ADR:

```text
docs/adr/ADR-004-local-database-choice.md
```

---

### API Integration Direction

External API integrations must be isolated from core application logic.

Provider-specific API logic should live in dedicated adapters or plugins.

External data should be normalized before storage or display.

Relevant ADR:

```text
docs/adr/ADR-005-api-integration-boundaries.md
```

---

### UI Direction

The UI should be:

- Dashboard-first
- Calm
- Clear
- Practical
- Modular
- Card-based
- Low clutter
- Plugin-consistent

The main dashboard should prioritize:

- Today’s appointments
- Upcoming events
- Time-sensitive tasks
- Important reminders
- Weather
- Transit when available
- Notes attached to events or recurring appointments

---

### Privacy Direction

HomeHub should avoid unnecessary cloud dependency.

Core household data should remain local unless the user explicitly enables an external integration.

External integrations should be optional and documented.

Sensitive data includes:

- Calendar details
- Event notes
- Recurring appointment notes
- Saved locations
- API credentials
- Personal household notes

---

### Security Direction

HomeHub should:

- Store credentials separately from ordinary app data.
- Prefer operating-system credential storage.
- Avoid committing local databases or secrets to Git.
- Avoid logging sensitive information.
- Keep external integrations explicit.
- Treat plugins as permission-bound modules.
- Avoid exposing a local web server to the network by default.

---

## Current Workflow

1. Work on one complete document, feature, or setup step at a time.
2. Add it to the correct file in VS Code.
3. Review for formatting and consistency.
4. Commit the completed unit of work.
5. Push to GitHub.
6. Update this `PROJECT_STATE.md` file when stopping work, taking a longer break, finishing a milestone, changing direction, or when the repo state becomes confusing.
7. Continue immediately to the next task.

---

## Next Task

Verify the existing scaffold rather than adding features:

- [x] Reproduce the frontend dependency install, lint and production build.
- [x] Verify backend health, dashboard and database initialization with a disposable database.
- [x] Establish automated CI checks and pin direct backend dependencies.
- [ ] Review local-only security and backup/migration requirements before storing real household data.
- [ ] Update architecture decision records to distinguish implemented choices from future proposals.

The [merged maintenance revision](https://github.com/ops-by-amber/home_hub/pull/2) passed [backend and frontend CI](https://github.com/ops-by-amber/home_hub/actions/runs/51956155575) on December 26, 2026. No live external integrations are implemented.

## Open architectural questions

- Plugin loading and sandboxing.
- External integration priorities and credential storage.
- Authentication and household profiles, if needed.
- Database migrations, backup/recovery and encryption.
- Whether a desktop wrapper will be useful after stabilizing the web prototype.

Resume from these stability tasks; do not restart stack selection or build a new module until the baseline is reliable.
