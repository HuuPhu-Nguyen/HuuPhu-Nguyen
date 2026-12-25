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

- **Languages:** Java, Go, Python, TypeScript, SQL
- **Frameworks and APIs:** Spring Boot, NestJS, Next.js, ConnectRPC with Protobuf, Restate
- **Data and messaging:** PostgreSQL, MySQL, SQLite, Redis, RabbitMQ, MinIO
- **Auth and payments:** Keycloak, OAuth 2.0 and OpenID Connect, Stripe
- **Testing and delivery:** JUnit 5, Testcontainers, Docker, Kubernetes, GitHub Actions

## Contact

Email me at nguyenhuuphu25042005@gmail.com, call +1&nbsp;223-269-7855, or find me on [LinkedIn](https://www.linkedin.com/in/phu-nguyen-4665b92ba/).
