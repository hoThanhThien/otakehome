---
title: "Update OptiSigns player on OptiSigns Pro Player (Gen 2) via script"
slug: "update-optisigns-player-on-optisigns-pro-player-gen-2-via-script-21449362442003"
article_id: "21449362442003"
source_url: "https://support.optisigns.com/hc/en-us/articles/21449362442003-Update-OptiSigns-player-on-OptiSigns-Pro-Player-Gen-2-via-script"
updated_at: "2026-12-04T20:39:35Z"
---

# Update OptiSigns player on OptiSigns Pro Player (Gen 2) via script

Article URL: https://support.optisigns.com/hc/en-us/articles/21449362442003-Update-OptiSigns-player-on-OptiSigns-Pro-Player-Gen-2-via-script

Last updated: 2026-12-04T20:39:35Z

If your Pro Player looks like the image below, read on. If it does not, read on [**Remote Commands for the OptiSigns Pro Player (Gen 3)**](https://support.optisigns.com/hc/en-us/articles/35577511423635-OptiSigns-Pro-Player-Advanced-Features).

![A black fanless OptiSigns Pro Player Gen 2 with two antennas, HDMI, VGA and two Ethernet ports](https://support.optisigns.com/hc/article_attachments/38310905084947)

## OptiSigns Pro Player Gen 2 Commands

You can install/update OptiSigns player on your OptiSigns Pro Player with 1 command line script:

```
 ~/bin/manual_update.sh
```

This script will download latest version of OptiSigns AppImage and run it.

You can use our Remote Access feature to access the OptiSigns Pro Player, go to this article & copy the command line and run on the Pi to update. It will save time vs. manually clicking & downloading methods.

Other command line scripts:

- If your TV has color saturation issues, run this command to fix it:

  ```
  wget -O- https://download.optisignsapp.com/pro-player/change-color-profile.sh | bash
  ```
- Overwrite the automatic security updates timing

  ```
  bash~/bin/override_upgrade_schedule.sh 23:30
  ```
- To lock the USB port, if you want to lock the device to prevent tampering fully.

  ```
  ~/bin/optisigns-lockusb.sh
  ```
- To unlock the USB port.

  ```
  ~/bin/optisigns-unlockusb.sh
  ```

If you have any additional questions or any feedback about OptiSigns, feel free to reach out to our support team at [support@optisigns.com](mailto:support@optisigns.com)

---

## Related Articles

- [OptiSigns Pro/ProMax Player Troubleshooting Guide](https://support.optisigns.com/hc/en-us/articles/40736654972563?ref=related)
- [OptiSigns Pro Player Advanced Features](https://support.optisigns.com/hc/en-us/articles/35577511423635?ref=related)
- [ProPlayer](https://support.optisigns.com/hc/en-us/articles/32272215514131?ref=related)
- [Remotely Control and Command OptiSigns Devices](https://support.optisigns.com/hc/en-us/articles/360055486554?ref=related)
