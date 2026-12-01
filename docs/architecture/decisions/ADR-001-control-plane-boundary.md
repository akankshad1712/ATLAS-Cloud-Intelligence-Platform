# ADR-001: Separate request validation from infrastructure execution

- **Status:** Accepted
- **Context:** A self-service API must not hold broad cloud permissions or run
  arbitrary infrastructure commands in request handlers.
- **Decision:** The API validates and records deployment intent. A separately
  secured workflow runner will execute approved jobs using scoped identity.
- **Consequences:** More components and asynchronous workflow handling are
  required, but blast radius, auditability and testability improve.
