# Workspace Inspector Demo

A small Python service used as a repository-onboarding exercise.

## Layout

- `service/` &mdash; the application package
- `service/scripts/setup.sh` &mdash; environment check

## Quick start

```bash
cd service
sh scripts/setup.sh
PYTHONPATH=src python3 -m inspector
```

The service only uses the Python standard library.
