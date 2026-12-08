---
title: 'God Said Let There Be Light, Not Audio or: Running SongBeamer on Linux Without Losing Your Faith or: I Want My Tuesday Back'
date: 2026-12-08 18:00:00
tags: ["Nixos"]
---

Did you ever have to help a fellow church brother display church gospel songs? Have you ever been asked to play some obscure song presentation format that nobody has ever heard of, simply because "you're studying computer science, so obviously you can do computer stuff"?

And have you ever tried installing this godforsaken, ridiculously overpriced piece of software, only to watch it hang indefinitely on startup?

Well, I have the solution! Introducing a Nix flake that disables all audio in SongBeamer, magically allowing it to start without getting stuck. Who needs sound anyway? It's a church presentation program, not a jukebox.

```nix
# SongBeamer (church projection software, Windows-only). The vendor ships
# Linux/Wine fixes, but the wayland wine driver hangs its startup: the main
# thread blocks forever in winmm/mmdevapi while querying audio devices, so
# the splash never hands over. Running plain X11 wine (via XWayland) with
# audio drivers disabled in the prefix starts fine. The program lives in
# ~/.wine-songbeamer-x11 (Inno Setup installer with /VERYSILENT).
{
  config,
  lib,
  pkgs,
  ...
}: let
  songbeamer = pkgs.writeShellScriptBin "songbeamer" ''
    exec env WINEPREFIX="$HOME/.wine-songbeamer-x11" \
      ${pkgs.wine}/bin/wine \
      "$HOME/.wine-songbeamer-x11/drive_c/Program Files/SongBeamer/SongBeamer.exe" "$@"
  '';

  songbeamer-desktop = pkgs.makeDesktopItem {
    name = "SongBeamer";
    desktopName = "SongBeamer";
    exec = "${songbeamer}/bin/songbeamer";
    icon = "applications-multimedia";
    categories = [ "AudioVideo" "Utility" ];
    startupNotify = false;
    # SongBeamer's startup blocks on audio-device queries under wine's
    # MMDevice API; without XDG_RUNTIME access to PipeWire it would break
    # differently, so keep network false and let it run in the session.
  };
in {
  environment.systemPackages = [
    pkgs.wine
    songbeamer
    songbeamer-desktop
  ];
}
```

{{< book image="/attachments/church_christ_jesus_girl.jpg" size="1.5" >}}

**Disclaimer:** Side effects of this flake may include sudden feelings of technological superiority, an uncontrollable urge to explain to the entire congregation what Nix is, spontaneous criticism of Windows, and the mistaken belief that you are now the church's officially appointed IT department. In rare cases, you may be asked to fix the projector, troubleshoot the pastor's laptop, recover a corrupted PowerPoint, or explain why the Wi-Fi isn't working. Prolonged exposure may result in being volunteered for every technical task in the parish. If symptoms persist, uninstall SongBeamer, leave the church, or consult a qualified systems administrator. No refunds for your lost Sundays. Audio functionality not included.

{{< /book >}}

