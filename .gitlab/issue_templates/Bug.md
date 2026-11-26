---
name: Bug Report
about: Create a report to help us fix a defect or unexpected behavior
title: "fix: [Short summary of the bug]"
labels: ["type::bug", "workflow::to-do", "priority::P2-medium"]
---

## 🐛 Bug Summary
<!-- A clear and concise description of what the bug is. -->

## 📱 Environment & Device Info
- **App Version**: `1.0.0+1` (or commit hash)
- **Device Model**: e.g., iPhone 15 Pro / Google Pixel 8 / Samsung S24
- **OS Version**: iOS 17.x / Android 14.x
- **Screen Resolution**: e.g. 390x844 (check narrow screen 320px overflow if UI)
- **Environment**: Development (`.env` local) / Staging / Production

---

## 🔁 Steps to Reproduce
1. Launch InfinityDocs app.
2. Navigate to '...'
3. Tap on '....'
4. Observe the failure.

---

## ❌ Expected vs Actual Behavior
- **Expected Behavior**: What should have happened.
- **Actual Behavior**: What actually happened (crash, freeze, visual overflow, incorrect data).

---

## 📸 Screenshots / Video / Logs
<!-- Attach screenshot, screen recording, or paste stack trace below -->

<details>
<summary>Click to view Crash Log / Stack Trace</summary>

```log
[Paste flutter / native logcat / Xcode console log here]
```
</details>

---

## 🔍 Root Cause Analysis (Optional / Dev Notes)
- Probable area: `lib/...`
- Regression from commit: <!-- e.g. 63caf63 -->

---

## ✅ Fix Verification Checklist
- [ ] Bug reproduced locally before fixing.
- [ ] Regression test added to `test/` suite.
- [ ] Verified fixed on affected device/OS version.
- [ ] `flutter analyze` and `flutter test` pass with 0 errors.

---

/label ~"points::2"
