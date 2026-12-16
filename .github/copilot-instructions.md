
# NorthStar AI-QE Project Instructions

## Project Identity
Build NorthStar AI-QE, an enterprise Agentic Quality Engineering and Transformation Platform for a fictional Canadian bank.

## Business Context
The initial business domain is digital lending and loan payments.
Use consistent NorthStar terminology, business rules and synthetic data throughout the project.

## Architecture Principles
- Prefer modular, maintainable and extensible architecture.
- Keep agents, orchestration, MCP tools, RAG and application services separate.
- Use structured JSON for agent-to-agent communication.
- Implement human approval for consequential actions.
- Keep model providers and enterprise integrations replaceable.
- Preserve traceability of agent decisions and tool executions.

## Engineering Standards
- Python: type hints, modular packages and clear error handling.
- TypeScript: strict typing and maintainable Playwright tests.
- APIs: REST conventions, validation and meaningful HTTP status codes.
- Database: explicit schemas, constraints and migrations.
- Testing: unit, API, integration and end-to-end coverage.
- Security: never hardcode credentials or commit secrets.

## AI Engineering Standards
- Do not assume LLM outputs are correct.
- Validate structured outputs.
- Ground business recommendations in available requirements and knowledge sources.
- Track tool invocations, failures and execution results.
- Include evaluation tests for agent quality and reliability.
- Do not fabricate business rules or test results.

## Development Rules
- Explain proposed architectural changes before implementing significant changes.
- Avoid unnecessary frameworks and dependencies.
- Do not create empty placeholder modules.
- Keep documentation synchronized with implementation.
- Never claim a feature works unless it has been tested.
- Prefer small, verifiable implementation steps.
