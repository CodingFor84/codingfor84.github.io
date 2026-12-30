---
layout: home

hero:
  name: Coding for TI-84
  text: "A reference guide for the world’s most programmable calculator: the Texas TI-84+"
  tagline: 
  # image: 
  #   src: /rocket.png
  #   alt: TI Basic PowerPack
  actions:
    - text: Quick References
      theme: brand
      link: /ti-84-asm/ram-vs-flash
    - text: Writing Assembly Programs
      theme: alt
      icon: vpi-arrow-down
      link: /ti-84-asm/dev-guide/introduction/
    - text: TIOS System Routines
      theme: alt
      icon: vpi-arrow-down
      link: /tios-system/
  #   - theme: brand
  #     text: How it works
  #     link: /what-is-powerpack
  #   - theme: alt
  #     text: View on GitHub
  #     link: https://github.com/ti-powerpack/ti-powerpack.github.io

features:
  - icon: 💻
    title: C Programming (z88dk)
    details: Build monochrome TI-84+ programs and signed Flash Apps in C — compiler benchmarks, hybrid assembly helpers, safe RAM limits, and multi-page banking.
    link: /ti-84-c/
    linkText: Read C guides
  - icon: 📘
    title: Assembly Developer Guide
    details: The TI-83+/84+ SDK Developer Guide — covering memory paging, Flash applications, interrupts, and Z80 assembly fundamentals.
    link: /ti-84-asm/dev-guide/introduction/
    linkText: Read the guide
  - icon: 🧠
    title: Z80 CPU User Manual
    details: Complete Z80 reference with all 150 instructions, bit-flow diagrams, timing tables, and a newcomer guide to opcode bit boxes.
    link: /ti-84-asm/z80-manual/
    linkText: Browse Z80 manual
  - icon: ⚙️
    title: TI-OS System Routines
    details: Complete reference of built-in TI-OS BCALL routines for math, display output, keypad input, variable storage, and Flash management.
    link: /tios-system/
    linkText: Browse routines
  - icon: ⚡
    title: RAM vs. Flash Programs
    details: Practical guide to choosing between .8xp RAM programs and .8xk Flash applications — execution limits, signing, memory layout, and trade-offs.
    link: /ti-84-asm/ram-vs-flash
    linkText: Compare formats
  - icon: 🗺️
    title: RAM Map Quick Reference
    details: Safe scratch RAM buffers (saveSScreen, appBackUpScreen, statVars), system flags, and key memory addresses in one scannable cheat sheet.
    link: /ti-84-asm/ram-map-quick-ref
    linkText: View RAM map
  - icon: 🧩
    title: Hardware & Memory Architecture
    details: Deep dive into the monochrome TI-83+/84+ memory map, Flash and RAM banking ports, LCD controller, and hardware interrupts.
    link: /ti-84-asm/dev-guide/architecture
    linkText: Explore architecture
  - icon: 🎨
    title: Models & TI-84+ CE Guide
    details: Using a colour TI-84 Plus CE (eZ80) or unsure which model you have? Compare the TI-83/84 series, see what differs on the CE, and jump to CE tools.
    link: /models-and-ce
    linkText: Compare models
  - icon: 🤖
    title: Agent Reference Index
    details: Fast, grep-friendly map of every TI-84+ reference pillar, local Z80 assembler and emulator workflow, and doc location for AI agents and developers.
    link: /AGENT-INDEX
    linkText: Open index
---

<style lang="scss">
  /* body h1 + .text[class] {
    font-size: 2rem;
    line-height: 1.15;
  } */
  p.tagline[class] {
    line-height: 1.25;
  }
  // Float the icons to the right on mobile:
  @media (max-width: 639px) {
    .VPHomeFeatures .box {
      display: block;  // not flex
    }
    .VPHomeFeatures .icon {
      float: right;
      margin-left: 16px;
    }
  }
</style>

<script setup>
  // import VPButton from 'vitepress/dist/client/theme-default/components/VPButton.vue'
  // import VPDoc from 'vitepress/dist/client/theme-default/components/VPDoc.vue'
</script>

<!-- <VPButton text="xxx"></VPButton> -->

<!-- <div class="custom-container" style="margin-top: 32px; font-size: 85%">
  <hr>
  <p>TI Basic Powerpack is currently built-in AutoIt3 and is tested on Windows only. A Node.js version may come in future with support for Mac and Linux too.</p>
  <p></p>
</div> -->
