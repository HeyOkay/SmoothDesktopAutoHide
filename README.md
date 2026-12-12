# Smooth Desktop Icons Auto-Hide

Automatically hides desktop icons when you're not using the desktop and smoothly reveals them with a fade or ripple when you are.

Requires Windows 10 version 1607 or newer on x64, including Windows 11.

![Drag-stack animation](https://raw.githubusercontent.com/HeyOkay/SmoothDesktopAutoHide/268b34cd51db8678c7a801d44c8436ef77455f79/assets/drag-stack-demo.gif)

*Selected icons gather into a stack while dragging and spread into their new positions after dropping.*

![Demo](https://raw.githubusercontent.com/HeyOkay/SmoothDesktopAutoHide/ce57ace13075e6360b75959a301553bb6703e25b/assets/ripple-demo-short.gif)

*Ripple appearance and hiding from the top-left and bottom-right corners of a desktop filled with neutral Windows icons.*

![Fade and drag-and-drop demo](https://raw.githubusercontent.com/HeyOkay/SmoothDesktopAutoHide/e3dbef46a6b94083301ccb6f2ba49e5b1493a516/assets/demo.gif)

*Dragging a file onto the desktop reveals the icons with a smooth fade-in; they fade out once the desktop loses focus.*

## Features

- **Auto-hide.** Icons fade out a few seconds after you leave the desktop. The countdown is paused while the desktop is the active surface, so icons never disappear while you're looking at them.
- **Click to show.** Choose a single or double left click to reveal hidden icons (single by default). Invisible icon positions do not obstruct the gesture. Mouse movement alone never reveals icons.
- **Double-click to hide.** Double-click empty desktop to hide the icons right away.
- **Drag & drop.** Dragging a file onto the desktop reveals the icons before you drop it.
- **Optional drag stack.** Press an already selected group to gather it immediately. A single icon gathers after holding the left button for 150 ms, or immediately when you start dragging, including quick drags of an initially unselected icon. Short clicks and ordinary opening do not start the effect. After moving, icons spread to their new positions and remain selected; cancellation returns them to their original places. Gathering has a slightly faster final stretch, while spreading retains its existing curve. Both use the Ripple duration, with a short distance-based stagger so distant icons respond promptly. Selection borders and backgrounds fade out during collection and fade back in during spreading.
- **Win32 UI Modernizer compatibility.** The drag animation preserves its DirectWrite labels and custom selection frames. Tested with the original installed **Win32 UI Modernizer (no custom dark theme)**; no modified Modernizer build is required.
- **Animated sorting.** With dragging and sorting animation enabled, sorting by name, size, item type or modification date fades out labels and shrinks icons at their old positions. Icons then grow into their new positions and labels fade back in, following the order chosen by Explorer. Another sort smoothly restarts the transition from its current state.
- **Stable layout on Refresh.** With manual arrangement, refreshing an unchanged desktop preserves existing icon positions, including intentional gaps.
- **Reveal on desktop activation.** A separate option controls reveal when using `Win+D`, the taskbar's **Show desktop** button, or minimizing the last window. It is enabled by default and never blocks these Windows actions. Manual clicks, drag and keyboard reveal work independently.
- **Smooth fade or ripple.** Ripple is the default and animates icons outward from the pointer with configurable spread and scale. No wallpaper dimming; works on all Virtual Desktops.
- **Safe while hidden.** Hidden icons can't be clicked and are deselected. Pressing a key on the desktop (including Delete, F2, Ctrl+A) reveals them instead of acting on invisible files.
- **Selection frame.** Holding the left button and dragging keeps the frame visible whether icons are shown or hidden. While hidden, the gesture never reveals icons or selects invisible files. A click reveals only after release; ordinary selection and file dragging remain native when icons are visible.

## How this differs from similar mods

- **[ZenDesktop: Desktop Icon Toggle and Auto-Hide](https://windhawk.net/mods/zen-desktop-toggle-icons)** toggles icons by double-click and hides them after N seconds without any input anywhere in the system (`GetLastInputInfo()`), restoring them on any input. This mod instead ties auto-hide to the desktop itself: the countdown starts when the desktop stops being the active surface and is paused while you're on it. It also adds a smooth fade, reveals the icons with a configurable single or double left click, and reveals them when a file is dragged onto the desktop.
- **[Desktop Icon Section Auto-Hide & Fluent Hover Reveal](https://windhawk.net/mods/desktop-icon-section-autohide)** reveals icons on hover and offers modes, per-app pinning and click-and-hold peek. This mod deliberately does **not** react to mouse movement: icons appear on clicks, drag, keyboard input or optional desktop activation, and stay while the desktop is in use. Settings cover hide timing, animation and reveal behavior.

## How it works

The desktop icon list remains the native Explorer control and handles clicks, selection, editing and drag & drop. Its icon image is refreshed when Explorer repaints changed content. Windows DirectComposition animates that transparent image independently of Explorer's message queue. The desktop window is never made layered, and the wallpaper is not part of the fading image. Showing and hiding react to events rather than constant polling. Disabling the mod releases the composition target and restores normal Explorer painting. If the selected effect is unavailable or fails, icons switch immediately to the requested visible or hidden state without a replacement animation. GPU and capture failures are retried automatically in the background. Once a fresh icon image is ready, subsequent transitions use the selected animation again.

## Settings

- **Enable Auto-hide** - hide icons automatically after leaving the desktop. When off, icons start visible and are hidden only by double-clicking empty desktop.
- **Hide after seconds** - delay before icons are hidden (1-60, default 5).
- **Animation duration (ms)** - fade or per-icon Ripple duration (50-1000, default 250).
- **Effect** - Ripple (default) or Fade. Both effects require a hardware graphics device and DirectComposition. Unsupported Ripple layouts switch visibility immediately; Ripple is never replaced with Fade.
- **Ripple spread (ms)** - delay across the wave (0-1500, default 380).
- **Ripple minimum scale (%)** - smallest icon scale (10-100, default 55).
- **Left clicks to show** - single or double, default single.
- **Reveal on desktop activation** - reveal on Win+D, the taskbar Show desktop button, and minimizing the last window (default enabled).
- **Use native Refresh layout** - let Explorer choose icon positions during Refresh (default disabled). With this off, the mod preserves manually arranged positions and gaps when the same unchanged items are present.
- **Animate icon dragging and sorting** - lift, gather and spread selected icons during dragging; fade and shrink icons out and back in when sorting (default disabled). Uses **Animation duration** and **Ripple spread**.

## Credits

- Ripple is adapted from [PR #1](https://github.com/HeyOkay/SmoothDesktopAutoHide/pull/1) by [wjjkld](https://github.com/wjjkld), preserving the current DirectComposition renderer and native desktop gestures.

- The paint-time opacity technique (blending icon and label drawing instead of making the ListView layered) follows [desktop-icon-section-autohide](https://github.com/ramensoftware/windhawk-mods/blob/main/mods/desktop-icon-section-autohide.wh.cpp) by Piyush Das, which builds on [desktop-icons-transparency](https://github.com/ramensoftware/windhawk-mods/blob/main/mods/desktop-icons-transparency.wh.cpp) by zed712969-crypto.
- Inspired by [ZenDesktop: Desktop Icon Toggle and Auto-Hide](https://github.com/ramensoftware/windhawk-mods/blob/main/mods/zen-desktop-toggle-icons.wh.cpp) by Lanbo, including its desktop window discovery approach (CreateWindowExW hook, `Progman`/`WorkerW` enumeration, subclassing `SHELLDLL_DefView` and `SysListView32`).
