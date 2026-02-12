---
document_type: "document"
authority_level: "operational"
version: "1.0.0"
last_updated: "2026-01-05"
created_by: "backfill-script"
status: "active"
title: "Organizational Restraints"
keywords: ["restraints"]
tags: []
category: "reference"
audience: ["developer"]
related_docs: []
dependencies: []
implements: []
supersedes: []
review_schedule: "annually"
owner: ""
deprecation_date: null
stability: "stable"
project: ""
component: ""
layer: ""
---
# Organizational Restraints

> Last Updated: 2025-07-31
> Version: 1.0.0
> Scope: Internal choices and self-imposed limitations

## Context

These are internal restraints we've chosen to impose on ourselves - decisions about how we operate, what technologies we use, and what standards we maintain. Unlike constraints (which are external), these are within our control and can be changed if needed.

## Technology Restraints

### Core Technology Stack
- **Runtime**: Node.js (serverless) only - no Python, Java, or other runtimes
- **Language**: TypeScript 5.x - no JavaScript without types
- **Framework**: Hono for APIs - lightweight and serverless-optimized
- **Database**: PostgreSQL only - no NoSQL or other SQL databases
- **Hosting**: Cloudflare Workers + Neon - no AWS, Azure, or GCP directly

### Frontend Standards
- **Framework**: React only - no Vue, Angular, or other frameworks
- **Routing**: Next.js App Router only - no Page Router or other routers
- **Styling**: TailwindCSS only - no styled-components, emotion, or CSS modules
- **Components**: shadcn/ui patterns - consistent component architecture
- **State**: React hooks + context - no Redux, Zustand, or external state management

### Development Tools
- **Package Manager**: npm only - no yarn, pnpm, or bun
- **Bundler**: Vite for development, Next.js for production
- **Testing**: Jest + React Testing Library - no Cypress, Playwright for now
- **Linting**: ESLint + Prettier with our custom config
- **Type Checking**: TypeScript strict mode - no any types allowed

### Infrastructure Choices
- **Deployment**: Cloudflare Pages/Workers only - no traditional servers
- **CDN**: Cloudflare - integrated with hosting platform
- **Secrets**: Azure Key Vault via Whispr - no environment variables
- **Monitoring**: Cloudflare Analytics + Sentry for errors
- **Auth**: NextAuth v5 - no Auth0, Cognito, or custom auth

## Process Restraints

### Development Workflow
- **Git Flow**: Feature branches + main - no gitflow or other branching strategies
- **Commits**: Conventional commits format required
- **Code Review**: All code requires review - no direct commits to main
- **Testing**: TDD approach - tests written before implementation
- **Documentation**: Code changes require documentation updates

### Release Management
- **Versioning**: Semantic versioning (semver) strictly followed
- **Branching**: Single main branch - no separate release branches
- **Deployment**: Continuous deployment from main - no manual releases
- **Rollback**: Feature flags for quick rollback - no version rollbacks

### Quality Standards
- **Code Coverage**: Minimum 80% test coverage required
- **Type Safety**: 100% TypeScript coverage - no any types
- **Performance**: Core Web Vitals must pass - no performance regressions
- **Security**: Automated security scanning on all PRs
- **Accessibility**: WCAG 2.1 AA compliance required

## Design & UX Restraints

### Design System
- **Component Library**: shadcn/ui only - no custom components without design review
- **Color Palette**: Predefined theme colors only - no custom colors without approval
- **Typography**: System fonts + selected Google Fonts only
- **Icons**: Lucide icons only - consistent icon family
- **Spacing**: TailwindCSS spacing scale only - no custom spacing values

### User Experience Principles
- **Mobile First**: All features must work on mobile devices
- **Progressive Enhancement**: Core functionality works without JavaScript
- **Loading States**: All async operations must show loading indicators
- **Error Handling**: All errors must have user-friendly messages
- **Accessibility**: Keyboard navigation required for all interactions

## Business Process Restraints

### Customer Engagement
- **Support Channels**: GitHub issues + email only - no chat or phone support initially
- **Documentation**: All features must have public documentation
- **Pricing**: Open source with paid enterprise features - no per-seat pricing
- **Contracts**: Standard terms only - no custom contract negotiations initially

### Development Priorities
- **Security First**: Security review required before feature release
- **Open Source**: Core framework remains open source
- **Community Driven**: Feature requests prioritized by community engagement
- **Backwards Compatibility**: Breaking changes only in major versions

### Team Collaboration
- **Communication**: Async-first communication - no required meetings
- **Time Zones**: Documentation over synchronous communication
- **Decision Making**: RFC process for architectural decisions
- **Knowledge Sharing**: All decisions must be documented publicly

## Content & Communication Restraints

### Documentation Standards
- **Language**: American English only for consistency
- **Tone**: Professional but approachable - no overly casual language
- **Format**: Markdown only - no Word docs or other formats
- **Structure**: Consistent heading hierarchy and navigation
- **Examples**: All documentation must include working code examples

### Marketing & Messaging
- **Claims**: No performance claims without benchmarks
- **Comparisons**: Factual competitor comparisons only
- **Testimonials**: Customer quotes require written permission
- **Content**: Educational content over promotional content

## Quality & Compliance Restraints

### Code Quality
- **Complexity**: Cyclomatic complexity < 10 per function
- **File Size**: Maximum 300 lines per file (excluding tests)
- **Function Size**: Maximum 50 lines per function
- **Import Depth**: Maximum 3 levels of nested imports
- **Duplication**: No code duplication without explicit justification

### Security Practices
- **Secrets**: No secrets in code or configuration files
- **Dependencies**: All dependencies must be vetted and regularly updated
- **Access Control**: Principle of least privilege for all systems
- **Audit Trail**: All administrative actions must be logged
- **Encryption**: All data encrypted at rest and in transit

### Performance Standards
- **Bundle Size**: Maximum 250KB for initial JavaScript bundle
- **API Response**: Sub-200ms response time for 95th percentile
- **Database**: Maximum 100ms query time for 95th percentile
- **Memory**: Maximum 128MB memory usage per function
- **Concurrent Users**: Support minimum 1000 concurrent users

## Rationale & Review Process

### Why These Restraints?

1. **Consistency**: Reduces cognitive load and decision fatigue
2. **Quality**: High standards ensure reliable, maintainable code
3. **Scalability**: Choices optimize for team growth and system scale
4. **Security**: Proactive security posture reduces risk
5. **Community**: Standards enable external contributions

### Review & Modification

**Quarterly Review Process:**
1. Evaluate effectiveness of current restraints
2. Assess impact on development velocity
3. Consider new technologies or approaches
4. Update restraints based on lessons learned
5. Document changes and rationale

**Emergency Changes:**
- Security vulnerabilities may override technology restraints
- Customer requirements may necessitate temporary exceptions
- All exceptions must be documented and time-bounded
- Path back to standard approach must be defined

---

*These restraints represent our chosen approach to building high-quality software. They can be modified as we learn and grow, but changes should be deliberate and well-reasoned.*