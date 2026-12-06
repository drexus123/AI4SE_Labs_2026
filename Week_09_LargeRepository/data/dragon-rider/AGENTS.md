<!-- Created by AI assistant using Copilot SDK in VS Code; model: gpt-6-luna. -->
# Instructions for dragon-rider

## Project
DRAGONRIDER is a Java feature-toggle library organized as a Maven multi-module project. The root `pom.xml` aggregates the modules; module POMs inherit shared versions and build configuration from it. The compiler source/target are Java 8, so retain Java 8 language compatibility.

## Build and test
Run Maven from this directory. Use `mvn test` for the whole project, or `mvn -pl <module-directory> -am test` to test a module and its reactor prerequisites. Tests use the repository's existing JUnit conventions. Choose the narrowest command that covers a change; do not assume an external datastore is available for tests.

## Change guidance
- Keep changes in the owning Maven module and preserve the core public contracts used by integrations and store adapters.
- When changing a store, keep persisted feature/property semantics and identifiers consistent with the core interfaces; add or update backend-focused tests.
- Prefer existing implementation and test patterns. Avoid unrelated dependency/version upgrades and generated-output changes.
- Read the nearest nested `AGENTS.md` for additional local guidance; these instructions apply throughout the repository.
