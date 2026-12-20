---
title: "Remotely Control and Command OptiSigns Devices"
slug: "remotely-control-and-command-optisigns-devices-360055486554"
article_id: "360055486554"
source_url: "https://support.optisigns.com/hc/en-us/articles/360055486554-Remotely-Control-and-Command-OptiSigns-Devices"
updated_at: "2026-12-07T21:34:27Z"
---

# Remotely Control and Command OptiSigns Devices

Article URL: https://support.optisigns.com/hc/en-us/articles/360055486554-Remotely-Control-and-Command-OptiSigns-Devices

Last updated: 2026-12-07T21:34:27Z

### In this article, we'll show you every way to control your screens remotely, from the portal and from your phone.

- [What You'll Need](#WhatYoullNeed)
- [Control a Single Screen](#ControlASingleScreen)
- [Remotely View and Control the Screen](#RemotelyViewAndControlTheScreen)
- [Send Commands to Many Screens at Once](#SendCommandsToManyScreensAtOnce)
- [Troubleshooting](#Troubleshooting)

Reboot a screen, take a screenshot of what it's showing, change its Wi-Fi or time zone, or see it live and use it, all from the OptiSigns portal or the OptiSigns Admin app on your phone. You can also send the same command to many screens at once.

These remote management tools come preinstalled on OptiSigns players such as the [OptiSigns Android Stick](https://shop.optisigns.com/products/optisigns-android-stick-player-2), Pro and [ProMax](https://shop.optisigns.com/products/optisigns-promax-signage-player), and are available on many other devices too.

---

## What You'll Need

- An OptiSigns [Pro Plus](https://www.optisigns.com/pricing) plan or higher.
- A screen that is paired and online. Commands can't reach a screen that is offline or powered off.
- To send commands to many screens at once: **Enable Remote Command** turned on by the account's Owner or Super Admin, and devices running a supported player version (see [Send Commands to Many Screens at Once](#SendCommandsToManyScreensAtOnce)).
- To control a screen from your phone: the [OptiSigns Admin app](https://www.optisigns.com/mobile-app), version 1.6.87 or later, and permission to edit the screen.

---

## Control a Single Screen

### Open the Remote Commands for a Screen

Go to **Screens**.

![OptiSigns portal top navigation with the Screens tab highlighted](https://support.optisigns.com/hc/article_attachments/58344243628435)

Find the screen you want to manage and click **Edit** at the end of its row.

In the **Edit Screen** window, click **Advanced**.

![Edit Screen window with the Advanced section highlighted](https://support.optisigns.com/hc/article_attachments/58344287896723)

At the bottom of the **Advanced** section is a row of green command buttons.

![Advanced section with the row of green command buttons highlighted](https://support.optisigns.com/hc/article_attachments/58344287899411)

|  |
| --- |
| **NOTE** |
| The buttons you see depend on the device, your plan and the device's current state, so a device may show fewer buttons than in these pictures. If the screen is offline, no buttons appear at all. |

### Reboot the Device

Click **Reboot**, then click **Reboot** again to confirm. The device restarts and is unavailable for a short while.

![Reboot Device confirmation asking whether to reboot this device](https://support.optisigns.com/hc/article_attachments/58344243636243)

### Take a Screenshot

Click the camera button, then click **Take screenshot** to confirm.

![Take Screenshot confirmation asking whether to take a screenshot of this device](https://support.optisigns.com/hc/article_attachments/58344287905171)

The screenshot appears in a gallery below the buttons, stamped with the date and time. The gallery keeps several screenshots: use the arrows or the thumbnails to move between them, and click one to enlarge it.

![Gallery below the command buttons showing what the device displays, stamped with the capture time](https://support.optisigns.com/hc/article_attachments/58344287907219)

### Add or Remove Wi-Fi

Click the Wi-Fi button. The **Wi-Fi access points** window lists the networks saved on the device. Click the trash icon next to a network to remove it.

To add a network, fill in **Wi-Fi SSID**, **Wi-Fi Security Type** and **Wi-Fi Password** below the list, turn on **Hidden** if the network doesn't broadcast its name, and click **Add**.

![Wi-Fi access points window listing saved networks above the form to add one](https://support.optisigns.com/hc/article_attachments/58344243641875)

### Set the Time Zone

Click the globe button. In **Set Timezone**, choose the time zone and click **Apply**.

![Set Timezone window with a time zone list, Cancel and Apply](https://support.optisigns.com/hc/article_attachments/58344243645331)

### View Device Info

Click the **i** button to see the device's hardware and network details. **Device Info** shows the Wi-Fi network and MAC address, display resolution and refresh rate, memory and storage use, temperature, uptime and time zone. The MAC address is handy when you need to find the device in a network monitoring tool.

![Device Info listing network, display, memory, storage, temperature and uptime](https://support.optisigns.com/hc/article_attachments/58344287912595)

### See the Remote Command History

Click the history button. **Remote Commands History** lists the commands sent to this screen, with their **Status**, **Result** and **Date**.

![Remote Commands History showing a screenshot command with its status, result and date](https://support.optisigns.com/hc/article_attachments/58344243648659)

### Use More Commands

Click the down arrow at the end of the button row to see more commands.

![More commands menu open below the command button row](https://support.optisigns.com/hc/article_attachments/58344243649043)

Which commands appear depends on the device:

- **Refresh & Relaunch** - Restart the OptiSigns app without rebooting the device. Useful when the screen is frozen or misbehaving.
- **Send HDMI CEC** - Turn the TV on or off with HDMI CEC commands. HDMI CEC must be turned on in the TV's settings.
- **Send RS232** - Turn the TV on or off with RS232 commands.
- **Storage Details** - Show how much of the device's storage is used and free.
- **Install OptiSigns Versions** - Install a different version of the OptiSigns app. If you install an older version, disable auto update first, or the device updates itself back to the latest version.
- **Disable Auto Update** or **Enable Auto Update** - Stop or restart automatic updates of the OptiSigns app.
- **Install APK** - Install an Android app from a direct link to its APK file.
- **OTA Update** - Update the device's software over the air. Some devices show **System update** instead.

---

## Remotely View and Control the Screen

Remote Control lets you see what's actually playing on the device and use its menus. This is different from **Preview**, which only shows an approximation of how an asset or playlist will look.

### From the Portal

In the **Advanced** section of **Edit Screen**, click **More**.

![Advanced section of Edit Screen with the More link highlighted](https://support.optisigns.com/hc/article_attachments/58344287919507)

Next to **Remote Control**, click **Activate**, then click **Activate** again to confirm.

![More settings with the Remote Control row and its Activate button highlighted](https://support.optisigns.com/hc/article_attachments/58344287922195)

Activating Remote Control for the first time can take several seconds. A **Remote** button then appears at the start of the button row. Click it to open the remote view of the device and use it with your mouse and keyboard.

![Command button row after activation with the Remote button highlighted](https://support.optisigns.com/hc/article_attachments/58344243654675)

### From Your Phone

The OptiSigns Admin app opens Remote Control in a viewer made for your phone. In the app, open the screen and expand **More**. Next to **Remote Control**, tap **Activate** if it isn't on yet and confirm, then tap **Open**. You can also tap **Remote** among the screen's **Advanced** device buttons.

The viewer fills your phone's screen and has two buttons:

- **Keyboard** - Opens your phone's keyboard. What you type, including Enter, goes to the screen.
- **Full screen** - Hides the app's bars for a bigger view. Tap **Exit full screen**, or go back, to return.

If what you type doesn't reach the screen, the viewer is in view-only mode. Tap the eye button in the viewer to take control.

If the main viewer can't connect, the app switches to a backup connection on its own and shows "Switched to backup connection". You don't need to install anything else. The **Keyboard** button isn't available on the backup connection, so type with the on-screen keyboard on your screen instead.

|  |
| --- |
| **NOTE** |
| The **Remote Control** tile on the app's home screen is a different feature: it turns your phone into a Bluetooth remote for an OptiSigns Android Stick in the same room. See [How to Use the Mobile App for Remote Control](https://support.optisigns.com/hc/en-us/articles/30304278652563). For everything else the app can do, see [How to Use the OptiSigns Mobile Admin App](https://support.optisigns.com/hc/en-us/articles/30003143806099). |

---

## Send Commands to Many Screens at Once

**Execute Remote Commands** sends a command or script to one screen, several screens, or every screen with a tag, all at once. Use it for mass provisioning, updates and troubleshooting.

It works on Windows, Linux, Raspberry Pi and macOS players, and on Android devices such as the OptiSigns Android Stick. The devices must run a recent player. The window lists the versions it needs: "Applicable to Win, Linux, Raspberry Pi version 4.3.1, OptiSigns Player 5.17.3 or newer".

### Turn On Remote Commands for Your Account

Remote command execution is off by default. For security reasons, only the account's Owner or Super Admin can turn it on or off.

Go to [Preferences](https://app.optisigns.com/app/s/preference-settings) and check **Enable Remote Command**.

![Preferences page with the Enable Remote Command checkbox highlighted](https://support.optisigns.com/hc/article_attachments/58344243655315)

### Execute Remote Commands

Go to **Screens**, click the three-dot button and click **Execute Remote Commands**.

![Screens page three-dot menu open with Execute Remote Commands highlighted](https://support.optisigns.com/hc/article_attachments/58344243661459)

|  |
| --- |
| **NOTE** |
| **Execute Remote Commands** only appears in this menu once **Enable Remote Command** is on, and only for account owners and admins. |

The **Execute Remote Commands** window has three parts:

- **Target** - Which devices get the command.
- **Command** - The command to run.
- **History / Execution status** - The commands you sent and their results.

![Execute Remote Commands window with Target, the Command box and the History / Execution status list](https://support.optisigns.com/hc/article_attachments/58344287925523)

For **Target**, choose one of these:

- **Screens** - Pick one or more screens by name.
- **Tags** - Send the command to every device with the tags you choose, for example all screens tagged "Windows" or "Raspberry Pi".

![Execute Remote Commands window with Target set to Tags](https://support.optisigns.com/hc/article_attachments/58344243662227)

In **Command**, type the command and click **Submit**. Write it for the operating system the devices run: for example a Linux shell command for OptiSigns Pro and ProMax players, a Windows command for Windows players, or an Android command for the OptiSigns Android Stick.

You can also pick a built-in command from the dropdown next to the command box. These work whatever the device's operating system is:

- **Refresh & Relaunch** - Works on any device.
- **Reboot Device** - Works on most devices, but not on some Android devices.

![Preset commands list open with Refresh and Relaunch and Reboot Device](https://support.optisigns.com/hc/article_attachments/58344243662867)

Each command you send appears under **History / Execution status** with its status and result.

### Stop a Device From Accepting Remote Commands

You can stop a single device from accepting remote commands. On the device, open the OptiSigns side menu, select **Advanced Options** and turn off **Execute Remote Commands**. The device then rejects any remote command.

![OptiSigns player side menu with Advanced Options open and the Execute Remote Commands switch highlighted](https://support.optisigns.com/hc/article_attachments/58344243663251)

---

## Troubleshooting

Here are a few common issues our customers can encounter, and their solutions.

#### The Command Buttons Don't Appear in Edit Screen

Check that the screen is online. An offline screen shows no command buttons. If it is online, check that your account is on Pro Plus or higher.

#### Execute Remote Commands Is Missing From the Screens Menu

The account's Owner or Super Admin needs to check **Enable Remote Command** in [Preferences](https://app.optisigns.com/app/s/preference-settings). The menu item is also only shown to account owners and admins.

#### "Execute Remote Command Is Disabled"

The device has remote commands turned off. On the device, open **Advanced Options** in the side menu and turn on **Execute Remote Commands**.

#### "Command Rate Limit Exceeded"

You sent too many commands in a short time. Wait a moment, then submit the command again.

#### Remote Control Is Missing in the Admin App

The **Remote Control** row appears only if you can edit the screen, your account includes advanced device management, and the device supports it. Update the app to the latest version from the App Store or Google Play.

#### The Admin App Can't Open Remote Control

The app shows a message that tells you what to do:

- **"Remote Control is turned off for this screen."** - Tap **Activate** next to **Remote Control**, then try again.
- **"The screen is offline or cannot be reached right now."** - Check that the screen is powered on and online.
- **"The screen could not be reached and its Remote Agent is not connected."** - Check that the screen is online and its Remote Agent is running.
- **"Remote access is temporarily unavailable."** - Wait a few minutes and try again. If it keeps happening, contact support.
- **"Remote Control needs a newer version of Android System WebView."** - Update Android System WebView from the Play Store. On an iPhone, update to iOS 16.4 or later.

---

## Contact Support

Visit the [OptiSigns Help Center](https://support.optisigns.com/hc/en-us) or contact [support@optisigns.com](mailto:support@optisigns.com) for additional help with remote control and commands.

---

## Related Articles

- [How to Use the OptiSigns Mobile Admin App](https://support.optisigns.com/hc/en-us/articles/30003143806099?ref=related)
- [How to Use the Mobile App for Remote Control](https://support.optisigns.com/hc/en-us/articles/30304278652563?ref=related)
- [Advanced: How to Install & Activate OptiSigns Remote Agent on Windows](https://support.optisigns.com/hc/en-us/articles/360057327693?ref=related)
- [How To Create and Use Operational Schedules (HDMI-CEC, RS-232)](https://support.optisigns.com/hc/en-us/articles/28598173096723?ref=related)
- [Edit Screen: What does each option do?](https://support.optisigns.com/hc/en-us/articles/360048914673?ref=related)
