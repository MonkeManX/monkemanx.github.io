---
title: 'Introduction to Setting Up NixOS'
date: 2025-07-23 09:00:00
tags: ["Linux"]
draft: True
---

A while ago my computer broke. I never quite figured out what exactly the problem was, but it was probably related to the motherboard. I thought this was a good opportunity for an upgrade, as my old PC was over 10 years old. So after I bought the parts and built my new PC, the question became which operating system to use. I knew that I would use Windows for the rare gaming I do, but in addition I wanted a second operating system, i.e. dual booting, for work-related stuff. My choice fell on NixOS, a Linux operating system that is fully deterministic. I had already been curious about NixOS but never managed to make it work, be it on a VM or on my Raspberry Pi, so this was a good opportunity to finally make NixOS work properly.

## Why NixOS?

There are many Linux distributions, almost as many as grains of sand on a beach, from the memey Hannah Montana operating system, the trusted stable Debian distribution, Ubuntu for the everyday man, Fedora for the corporate worker, to Arch and Gentoo for the tinkerer.

NixOS is special in that it promises a fully deterministic, declarative operating system that is resistant to breakage. In most operating systems, if you want to install software, you either download the software from your internet browser and run it like in Windows, or you use a package manager like in Debian, `sudo apt-get install firefox`, or in Arch, `sudo pacman -S firefox`.
NixOS differs from both of these imperative approaches, where one piece of software is installed after another in a sequential manner, with a declarative approach: we have one file in which we write the software that we want to install, and it gets installed for us.

Why would we want this? It has numerous advantages.
(1) Because all the software installed on your system is described in a single file, you can copy this file to another system that runs Nix and you will have all the software described above it.
(2) Because everything is written in a file, we can take hashes of the current software, which gives us a unique (we can still have hash collisions) identifiable string that represents the currently installed software and, importantly, its version. This allows us, when moving the file to another system, to install not only the exact same software but also the exact same version. For example, if you run neovim version 0.9 on one system and copy the software file to another system running Nix, you will also have neovim running in exactly the same version, 0.9.
(3) Software updates can introduce regressions, bugs or other changes that break the software. This is especially problematic for systems that use a rolling release, meaning that software in the operating system gets updated as soon as a new update is available, as opposed to a release cycle where software is released in cycles, allowing for better testing. But even with release cycles, bugs can slip through the testing phase. In a normal operating system you need to hope that a system-destroying bug does not slip through (which almost never happens), or else you would need to reinstall your whole system. Even if a single piece of software breaks, you need to uninstall the new version and reinstall an older one. In NixOS, because we keep hashes of the software and of old software on the system, when a bug occurs we can simply roll back the operating system to an older configuration with the press of a button.
(4) Updating your system in NixOS is fully atomic. This means either the update succeeds and all your software is updated, or it fails; you will never have a mix of half-broken software and working software.
(5) The fully deterministic nature of NixOS goes beyond simply keeping track of the versions of the software you are running. It also keeps track of your whole operating system and, with the use of extensions, even all the settings of your software. For example, in the declarative file you can write down your hostname, user accounts or keyboard layout, and when you copy the file to another system all of this will remain.
(6) Because all configuration of both software and the operating system can be done in one file in one place, you don't need to scour through all your `.config` files or other places. You can make your settings changes all at one place, by simply changing some lines in the Nix configuration file.
(7) You will also never have to deal with dependency conflicts ever again, because NixOS gives every library and piece of software a unique hash. It can differentiate between one software needing to use an older library while another software needs the newer version of the same library.

But it's not all sunshine and rainbows in Nix. NixOS also has some disadvantages.
(1) The learning curve of NixOS is high, because all configuration files of NixOS are written in its own functional programming language, Nix. You will need to learn the language to a certain extent, at least to make changes.
(2) The documentation of NixOS is not great. There are so many settings, and each piece of software exposes many of them, so not everything can be documented, and it is often hard to know what a setting is called in order to change a given thing. Often one needs to scour GitHub Nix repos to see how someone else did it, to learn how to do it in NixOS.
(3) Another big problem is that if you have errors in your configuration, the errors produced by your NixOS system are often obscure and it is not clear what they mean. I myself am unsure whether this is just the nature of lazily evaluated functional programming languages, or whether the Nix language itself is at fault (probably both to a certain extent, though I will say that Haskell, which is equally lazily evaluated and functional, also has many rather obscure errors).
(4) It is also important to keep in mind that, because NixOS keeps hashes of all the software you install and of older libraries, you will need more disk space than on a regular Linux operating system, though I personally feel it is manageable.
(5) Setting up development environments can be harder, because they also "need" to be deterministic.

What personally attracted me to NixOS is the promise of one deterministic file in which I can keep track of my whole operating system, all my settings and configuration. When I move this file to another machine, my system will be exactly the same. In other words, you need to make your operating system configuration file once, and then theoretically you will never need to touch it again. In practice, you will sometimes need to, if you want to install or update software or change settings.


## What this article is about

An important caveat: when I said that even the versions of the software are fully deterministic, this is not entirely true. NixOS configuration can be written in two ways: (1) the "normal" way and (2) the flakes way. In the flakes way the versions are fully deterministic, similar to other software managers like `cargo` from Rust: it creates a `.lock` file in which all the version numbers are listed. This is not done in (1), where the versions are not fully deterministic. If this tells you something: (2) can be understood as purely functional, including its inputs such as where software comes from, whereas (1) is not purely functional, as its inputs are not fully deterministic.

We already talked about how NixOS has one configuration file that deterministically describes the whole system, but this is not entirely true. Since the configuration file is written in the programming language `nix`, it is equally possible to separate the file into multiple other files, each with a different concern. Think of it like an object-oriented programming project, where you have different classes for different sections of the project; you can do the same thing in Nix. As such, there exist many possible ways to structure one's configuration, if one chooses to use multiple files.

In the following article I want to explain one possible way to structure a NixOS configuration, filled with example applications, so that in the end you will have a fully working environment with all the important software, and a NixOS configuration that is structured in such a way that it can be easily customized.

My NixOS config is heavily inspired by [Nixy], so another way to think about this article is as an attempt to explain their NixOS configuration, sprinkled with some of my own shit.


## Installing NixOS: A Walk in the Park

Okay, you are now convinced by amazing prose to give NixOS a try, but where do I start? I am glad you asked, because this is what this whole thing is about.

The first thing we need to do is create a bootable medium. In our case, that is a USB stick on which we install the NixOS operating system; from this USB stick we will later boot and install NixOS.

So you will need:
- A USB stick of at least 5 GiB
- A working computer
- An internet connection

Head to the [NixOS]() homepage and follow the download link. You will have the option to choose from minimal, GNOME and KDE, which are different desktop environments, i.e. how your desktop will look and feel: KDE feels more like Windows, GNOME more like Android or Apple.
The exact choice doesn't matter that much, as we will change it later on. Don't choose minimal, though, if you don't want to start from a terminal. I picked KDE.

Next we need software which will flash the downloaded NixOS ISO onto our USB stick. For Windows, [rufus]() is a good option; on Linux I like [pop-flasher](). You might get a warning that the ISO chosen is not supported; I think you can ignore that.

Once that is done, it's time to install NixOS. Put the USB stick into the computer you want to install it on, shut down the PC and start it again. You will need to get into the boot menu, which requires pressing a key when your PC starts up. The exact key differs from mainboard to mainboard; if you know your mainboard manufacturer you can google it, otherwise you can try one of these common keys: `F10`, `F11`, `F12`, `DEL`.
If you have arrived in the boot menu, select the USB stick for booting. If you don't know its name, you should be able to recognize the USB stick by its storage size, which should be far smaller than your physical disk.

After you have booted, you should be in a live NixOS environment. From here on you should be able to install NixOS using the installer. The installer should be rather straightforward; just follow it and install. After that you can shut down the PC, remove the USB stick and start the PC again, and you should now boot into NixOS.


## NixOS: The Basics

Before we go all in with the customization and ricing and more advanced stuff, we need to go through the basics. Lame, I know, but necessary, especially because NixOS has rather poor documentation and numerous commands that seemingly all do the same thing while having different names.

For starters, you will find the configuration files in `/etc/nixos`. It should consist of two files: `configuration.nix` and `hardware-configuration.nix`. The former defines your entire operating system and software; this is where you make changes if you want to install new software or adjust settings. The latter is automatically generated based on the hardware your computer uses and defines things like the disks you have, where the BIOS is installed and so on. You will almost never need to touch this, and if you do, you will probably already know what you are doing.




I won't go over the syntax of the programming language Nix which NixOS uses. It is rather similar to other functional languages, and I think the most important things you will learn by doing. I'll try to explain syntax that is unclear when it comes up.


## It Begins or The End is already built in the Beginning



## A Dirge of Windows and Linux: Failing, more Failing and Succeeding

This is about my struggle to dual-boot NixOS and Windows; you can skip this if you are not interested. If you want to dual-boot, the single most important advice I can give you is **install Windows first**, then install NixOS. Though I do think you will learn a thing or two about how to fix a broken setup.
