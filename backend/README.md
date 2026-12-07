# Backend (Spring Boot)

Public API for the Next.js dashboard. It owns Postgres, the recommendation/feedback
lifecycle, and calls the stateless Python ML service (`ml/service`) over HTTP.

Status: **not scaffolded yet** - see the GitHub issues labelled `backend`.

Planned stack: Java 21, Spring Boot 3, Gradle, Spring Web + Validation, Spring Data JPA,
Flyway, PostgreSQL, springdoc-openapi, JUnit 5 + Testcontainers.

Contract: [`docs/READMEs/api_reference.md`](../docs/READMEs/api_reference.md).
