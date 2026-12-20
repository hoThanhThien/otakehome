---
title: "Clean install OptiSigns on Raspberry Pi/Linux"
slug: "clean-install-optisigns-on-raspberry-pi-linux-4411956075027"
article_id: "4411956075027"
source_url: "https://support.optisigns.com/hc/en-us/articles/4411956075027-Clean-install-OptiSigns-on-Raspberry-Pi-Linux"
updated_at: "2026-11-25T17:53:58Z"
---

# Clean install OptiSigns on Raspberry Pi/Linux

Article URL: https://support.optisigns.com/hc/en-us/articles/4411956075027-Clean-install-OptiSigns-on-Raspberry-Pi-Linux

Last updated: 2026-11-25T17:53:58Z

To completely clean out old installation of OptiSigns on Linux or Raspberry Pi

Please run:

```
rm -rf ~/.config/OptiSigns
rm ~/.config/autostart/'OptiSigns Digital Signage.desktop'
```

Also delete the long string text on this ~/.config folder

Then install the new AppImage download from <https://www.optisigns.com/download>
