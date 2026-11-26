---
name: Feature / User Story
about: Propose a new feature, capability, or user-facing story
title: "feat: [Short Title]"
labels: ["type::story", "priority::P2-major", "workflow::backlog"]
---

## 👤 User Story
**As a** [type of user]  
**I want to** [perform an action / have a specific capability]  
**So that** [benefit / value proposition]

---

## 🎯 Context & Business Value
<!-- Why is this needed? What problem does it solve? Link to relevant documentation, Figma, or Jira reference -->
- **Component**: `component::ui` | `component::api` | `component::sync`
- **Related Epic**: <!-- e.g., epic::checkout, epic::auth -->
- **Figma / UI Design**: <!-- Link to design asset or screenshot -->

---

## 📋 Acceptance Criteria (BDD / Gherkin)
```gherkin
Scenario: [Successful scenario title]
  Given the user is on [screen or state]
  When the user [performs action]
  Then [expected result]
  And [additional condition]

Scenario: [Edge case / Error handling scenario]
  Given [condition]
  When [action]
  Then [error message or fallback UI is shown]
```

---

## 🛠️ Technical Implementation Notes
- **State / Data layer**: models, repositories, data sources
- **Platform dependencies**: iOS / Android native permissions or APIs
- **Security / Offline**: storage impact, offline behavior

---

## ✅ Definition of Done (DoD)
- [ ] Code follows the project's architectural guidelines.
- [ ] Unit & widget/integration tests written and passing.
- [ ] No static analysis warnings.
- [ ] Verified on both iOS and Android (narrow & large screens).
- [ ] Pull request reviewed and approved by at least 1 peer.
