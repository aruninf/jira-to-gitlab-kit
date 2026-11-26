---
name: Feature / User Story
about: Propose a new feature, capability, or user-facing story
title: "feat: [Short Title]"
labels: ["type::story", "workflow::backlog", "priority::P2-medium"]
---

## 👤 User Story
**As a** [type of user, e.g. Household Admin, Policy Holder]  
**I want to** [perform an action / have a specific capability]  
**So that** [benefit / value proposition]

---

## 🎯 Context & Business Value
<!-- Why is this needed? What problem does it solve? Link to relevant documentation, Figma, or Jira reference -->
- **Component**: `component::ui-ux` | `component::ocr` | `component::sync` | `component::vault` | `component::connectors`
- **Related Epic**: <!-- e.g., epic::cloud-sync, epic::view-modes -->
- **Figma / UI Design**: <!-- Link to design asset or screenshot from ui-design/ -->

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
- **State Management**: BLoC / Event / State updates required
- **Data Layer**: Models, Repositories, Local/Remote DataSources
- **Platform Dependencies**: iOS / Android native permissions or APIs
- **Security / Offline**: Encrypted local storage impact, network offline behavior

---

## ✅ Definition of Done (DoD)
- [ ] Code follows Flutter & Dart architectural guidelines (`lib/presentation`, `lib/domain`, `lib/data`, `lib/core`).
- [ ] Unit & widget tests written and passing (`flutter test`).
- [ ] No static analysis warnings (`flutter analyze`).
- [ ] Verified on both iOS Simulator and Android Emulator (narrow & large screens).
- [ ] Documented in GitLab Wiki if architecture/API changes occurred.
- [ ] Merge Request reviewed and approved by at least 1 peer.

---

/label ~"points::3"
/estimate 2d
