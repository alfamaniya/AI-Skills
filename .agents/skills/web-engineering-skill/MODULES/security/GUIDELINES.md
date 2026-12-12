# Security Engineering

- Threat-model relevant user input, trust boundaries, data flows, storage, network calls, and third-party scripts.
- Prevent XSS through safe DOM APIs and context-appropriate output encoding; avoid unsafe HTML injection.
- Validate inputs; use allowlists where feasible. Client-side validation never replaces server-side validation.
- Avoid eval-like execution, unsafe deserialization, and dynamic code construction.
- Protect secrets; never commit credentials. Use repository/environment secret stores.
- Review dependency provenance, versions, licenses, update cadence, and known vulnerabilities when dependencies exist.
- Apply least privilege to GitHub tokens, Actions, deploy keys, and environments.
- Review CSP, security headers, HTTPS, cookie flags, and CORS where relevant to the hosting architecture.
- Report severity, exploitability, affected surface, mitigation, and residual risk.
