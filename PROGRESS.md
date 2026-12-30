# BloodShot progress

- Verified the Linux 0.0.28 archive checksum and resolved official dependencies.
- Implemented PNG/JPEG IO, bounds checks, editable documents, history and inverse coordinates.
- First check passed and six native tests passed on Linux.
- Implemented compositing, privacy masks and annotation geometry. Integrated editor actions with dialogs and an isolated capture adapter. Recorded release measurements on synthetic images.
- Connected the native Runner and GPU image preview. Verified the Linux release in a virtual X11 display with mouse-driven tool selection, rectangle, deletion, light theme, framing and text. The 2× offscreen screenshot uses the editable example project.
- Fixed zoom rounding after a regression test exposed a one-pixel center drift. Added exact-width input and an unsaved edits prompt.
- Linux results were 19/19 native tests, a clean check and zero lint findings. Built in release mode with locked dependencies as workspace members. The fetched-package build with a custom Clang wrapper rejected nonstandard compiler header paths.
- Reserved space for AppKit window controls in the desktop toolbar. Added a layout regression test and a manual Retina check.
- A local macOS launch with `blood run` was confirmed. The hardware validation matrix is still pending.
