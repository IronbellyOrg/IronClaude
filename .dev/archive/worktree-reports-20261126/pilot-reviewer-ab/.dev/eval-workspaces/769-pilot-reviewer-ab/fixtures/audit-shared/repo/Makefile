# Build and release helpers for tally.
DEPLOY_TARGET ?= old-deploy

.PHONY: deploy release docs-release sync-dev

deploy:
	./scripts/$(DEPLOY_TARGET).sh

release:
	./scripts/release.sh

docs-release:
	./scripts/release-docs.sh

sync-dev:
	cp -r src/superclaude/skills/. .claude/skills/
