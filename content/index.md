---
layout: home

hero:
  name: Coding for TI-84
  text: "A reference guide for the world’s most programmable calculator: the Texas TI-84+"
  tagline: Powerpack assists with coding TI&#8209;Basic 8XP programs for TI&#8209;84+ calculators — compiling and compressing them to provide new features, trim file size, and make coding a more enjoyable experience.
  # image: 
  #   src: /rocket.png
  #   alt: TI Basic PowerPack
  # actions:
  #   - text: Download
  #     icon: vpi-arrow-down
  #     link: /download
  #   - theme: brand
  #     text: How it works
  #     link: /what-is-powerpack
  #   - theme: alt
  #     text: View on GitHub
  #     link: https://github.com/ti-powerpack/ti-powerpack.github.io

# Icons are from https://lucide.dev/icons/
# features:
  # - icon: //
  #     # dark: /dark-feature-icon.svg
  #     # light: /light-feature-icon.svg
  #   title: Strip comments, blank lines, and other unnecessary characters
  #   details: You can now add indents, spacing, and long descriptive comments throughout your program, keeping it easy to read and maintain, without worrying about increasing the final file size.
  #   link: /features/strip-comments
  #   linkText: More
  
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
