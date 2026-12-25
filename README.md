<p>
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="./assets/banner-dark.svg">
    <img src="./assets/banner-light.svg" alt="Phu Nguyen, backend builder and researcher" width="100%">
  </picture>
</p>

I'm Phu, a Computer Science and Mathematics student at Dickinson College with a minor in Music, graduating in May 2027. I build backend systems, and I'm studying how transformers compute.

## Projects

### [TaskFlow 2](https://github.com/HuuPhu-Nguyen/Task-Flow-2)

A distributed task runner in Java 21, with RabbitMQ for messaging, SQLite for state, and MinIO for large payloads. Tasks are handed out on leases and may run more than once, but only one result per task is committed: an expired lease is reassigned, and a late result from the old assignment is rejected.

In a 100,000-task test with duplicate messages, late results, executor disconnects, and restarts of RabbitMQ and the coordinator, every task completed and no duplicate or outdated result was accepted ([test report](https://github.com/HuuPhu-Nguyen/Task-Flow-2/blob/main/docs/reports/correctness-chaos.md), [guarantees](https://github.com/HuuPhu-Nguyen/Task-Flow-2/blob/main/docs/GUARANTEES.md)).

### [E-commerce API](https://github.com/HuuPhu-Nguyen/EcommerceAPI)

A checkout and payments API in Spring Boot and PostgreSQL, with Keycloak for authentication and a Stripe sandbox integration, built to prevent duplicate charges. Retrying a payment with the same idempotency key returns the original response, and reusing a key with a different request is rejected. Every capture and refund is written to an append-only ledger, and a reconciliation report flags any successful payment that has no ledger entry ([how payments stay correct](https://github.com/HuuPhu-Nguyen/EcommerceAPI#how-payments-stay-correct)).

CI runs the integration tests against PostgreSQL in Testcontainers and fails the build below 80% line coverage.

## Tools

<!-- Icons are 40px wide. height="48" leaves 4px of blank space above and below each one. -->

**Languages**<br>
<picture><source media="(prefers-color-scheme: dark)" srcset="./assets/icons/Java-Dark.svg"><img src="./assets/icons/Java-Light.svg" alt="Java" title="Java" width="40" height="48"></picture>
<picture><img src="./assets/icons/GoLang.svg" alt="Go" title="Go" width="40" height="48"></picture>
<picture><source media="(prefers-color-scheme: dark)" srcset="./assets/icons/Python-Dark.svg"><img src="./assets/icons/Python-Light.svg" alt="Python" title="Python" width="40" height="48"></picture>
<picture><img src="./assets/icons/TypeScript.svg" alt="TypeScript" title="TypeScript" width="40" height="48"></picture>
<picture><source media="(prefers-color-scheme: dark)" srcset="./assets/icons/SQL-Dark.svg"><img src="./assets/icons/SQL-Light.svg" alt="SQL" title="SQL" width="40" height="48"></picture>

**Frameworks and APIs**<br>
<picture><source media="(prefers-color-scheme: dark)" srcset="./assets/icons/Spring-Dark.svg"><img src="./assets/icons/Spring-Light.svg" alt="Spring Boot" title="Spring Boot" width="40" height="48"></picture>
<picture><source media="(prefers-color-scheme: dark)" srcset="./assets/icons/NestJS-Dark.svg"><img src="./assets/icons/NestJS-Light.svg" alt="NestJS" title="NestJS" width="40" height="48"></picture>
<picture><source media="(prefers-color-scheme: dark)" srcset="./assets/icons/NextJS-Dark.svg"><img src="./assets/icons/NextJS-Light.svg" alt="Next.js" title="Next.js" width="40" height="48"></picture>
<picture><source media="(prefers-color-scheme: dark)" srcset="./assets/icons/ConnectRPC-Dark.svg"><img src="./assets/icons/ConnectRPC-Light.svg" alt="ConnectRPC" title="ConnectRPC" width="40" height="48"></picture>
<picture><source media="(prefers-color-scheme: dark)" srcset="./assets/icons/Protobuf-Dark.svg"><img src="./assets/icons/Protobuf-Light.svg" alt="Protobuf" title="Protobuf" width="40" height="48"></picture>
<picture><source media="(prefers-color-scheme: dark)" srcset="./assets/icons/Restate-Dark.svg"><img src="./assets/icons/Restate-Light.svg" alt="Restate" title="Restate" width="40" height="48"></picture>

**Data and messaging**<br>
<picture><source media="(prefers-color-scheme: dark)" srcset="./assets/icons/PostgreSQL-Dark.svg"><img src="./assets/icons/PostgreSQL-Light.svg" alt="PostgreSQL" title="PostgreSQL" width="40" height="48"></picture>
<picture><source media="(prefers-color-scheme: dark)" srcset="./assets/icons/MySQL-Dark.svg"><img src="./assets/icons/MySQL-Light.svg" alt="MySQL" title="MySQL" width="40" height="48"></picture>
<picture><img src="./assets/icons/SQLite.svg" alt="SQLite" title="SQLite" width="40" height="48"></picture>
<picture><source media="(prefers-color-scheme: dark)" srcset="./assets/icons/Redis-Dark.svg"><img src="./assets/icons/Redis-Light.svg" alt="Redis" title="Redis" width="40" height="48"></picture>
<picture><source media="(prefers-color-scheme: dark)" srcset="./assets/icons/RabbitMQ-Dark.svg"><img src="./assets/icons/RabbitMQ-Light.svg" alt="RabbitMQ" title="RabbitMQ" width="40" height="48"></picture>
<picture><source media="(prefers-color-scheme: dark)" srcset="./assets/icons/MinIO-Dark.svg"><img src="./assets/icons/MinIO-Light.svg" alt="MinIO" title="MinIO" width="40" height="48"></picture>

**Auth and payments**<br>
<picture><source media="(prefers-color-scheme: dark)" srcset="./assets/icons/Keycloak-Dark.svg"><img src="./assets/icons/Keycloak-Light.svg" alt="Keycloak" title="Keycloak" width="40" height="48"></picture>
<picture><source media="(prefers-color-scheme: dark)" srcset="./assets/icons/OAuth-Dark.svg"><img src="./assets/icons/OAuth-Light.svg" alt="OAuth 2.0" title="OAuth 2.0" width="40" height="48"></picture>
<picture><source media="(prefers-color-scheme: dark)" srcset="./assets/icons/OpenID-Dark.svg"><img src="./assets/icons/OpenID-Light.svg" alt="OpenID Connect" title="OpenID Connect" width="40" height="48"></picture>
<picture><source media="(prefers-color-scheme: dark)" srcset="./assets/icons/Stripe-Dark.svg"><img src="./assets/icons/Stripe-Light.svg" alt="Stripe" title="Stripe" width="40" height="48"></picture>

**Testing and delivery**<br>
<picture><source media="(prefers-color-scheme: dark)" srcset="./assets/icons/JUnit-Dark.svg"><img src="./assets/icons/JUnit-Light.svg" alt="JUnit 5" title="JUnit 5" width="40" height="48"></picture>
<picture><source media="(prefers-color-scheme: dark)" srcset="./assets/icons/Testcontainers-Dark.svg"><img src="./assets/icons/Testcontainers-Light.svg" alt="Testcontainers" title="Testcontainers" width="40" height="48"></picture>
<picture><img src="./assets/icons/Docker.svg" alt="Docker" title="Docker" width="40" height="48"></picture>
<picture><img src="./assets/icons/Kubernetes.svg" alt="Kubernetes" title="Kubernetes" width="40" height="48"></picture>
<picture><source media="(prefers-color-scheme: dark)" srcset="./assets/icons/GithubActions-Dark.svg"><img src="./assets/icons/GithubActions-Light.svg" alt="GitHub Actions" title="GitHub Actions" width="40" height="48"></picture>

## Contact

Email me at nguyenhuuphu25042005@gmail.com, call +1&nbsp;223-269-7855, or find me on [LinkedIn](https://www.linkedin.com/in/phu-nguyen-4665b92ba/).
