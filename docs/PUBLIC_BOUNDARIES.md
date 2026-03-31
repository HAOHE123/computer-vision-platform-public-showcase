# Public Boundaries

This repository is built from a white-list process. Nothing here should be treated as a sanitized copy of private runtime code.

## Allowed

- public-safe narrative documentation
- capability maps and manifests
- abstract interfaces and DTO-like types
- pseudocode modules that intentionally stop before implementation
- audit artifacts describing what was excluded

## Forbidden

- frontend implementation or design system details
- backend route handlers, services, or call chains
- schema definitions, migrations, or persistence logic
- internal workflow documents, redesign notes, or roadmap files
- historical archive material and legacy runtime traces
- credentials, DSNs, internal addresses, or internal identities

## Naming Policy

Public module names may differ from internal module names. This repository uses capability-first naming to reduce reverse engineering value.

## Disclosure Policy

If a future file makes it easier to reconstruct private architecture, it should be rewritten at a higher level or removed entirely.

