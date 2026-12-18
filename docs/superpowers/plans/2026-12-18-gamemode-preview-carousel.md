# GameMode Guest Preview and Central Game Carousel

**Goal:** Keep bottom navigation visible, let guests preview Home and installed apps, and replace the Games vertical list with a centre-focused swipeable launcher carousel.

**Architecture:** Extend the generated MainActivity patch pipeline. Local preview registration gates Profiles, History and Update Centre while Home and Games remain browsable. A reusable Compose carousel discovers launchable packages, displays the centred selection with adjacent titles, supports horizontal swipes, and launches the selected app.

**Tech Stack:** Kotlin, Jetpack Compose, Android PackageManager, Python patch script, GitHub Actions.

**User-approved requirements:** Visible Preview Mode label; limited guest preview; full local prototype areas unlock after sign-up; central floating app carousel; persistent bottom navigation.

**Constraints:** Preserve landscape orientation and sci-fi HUD style. Do not claim local registration is online authentication. Do not claim profiles tune CPU/GPU clocks or thermal limits.

**Review focus:** Empty app library; one-app library; swipe wrap-around; guest access boundaries; no password persistence.

- [ ] Test patch transformations.
- [ ] Add preview gating and carousel patch.
- [ ] Wire tests and patch into Android workflow.
- [ ] Verify debug and signed release APK builds.
