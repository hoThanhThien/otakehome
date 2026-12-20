---
title: "OptiSigns Pro Player Advanced Features"
slug: "optisigns-pro-player-advanced-features-35577511423635"
article_id: "35577511423635"
source_url: "https://support.optisigns.com/hc/en-us/articles/35577511423635-OptiSigns-Pro-Player-Advanced-Features"
updated_at: "2026-12-08T23:31:51Z"
---

# OptiSigns Pro Player Advanced Features

Article URL: https://support.optisigns.com/hc/en-us/articles/35577511423635-OptiSigns-Pro-Player-Advanced-Features

Last updated: 2026-12-08T23:31:51Z

### In this article, we'll show you how to use the advanced features of your OptiSigns Pro or ProMax Player.

- [What You'll Need](#WhatYoullNeed)
- [OTA Updates](#OTAUpdates)
- [The About Screen and Advanced Settings](#TheAboutScreen)
- [System Terminal and SSH](#OpenTheSystemTerminal)
- [Perform a Factory Reset](#PerformAFactoryReset)

The [OptiSigns Pro Digital Signage Player](https://shop.optisigns.com/collections/shop-page/products/optisigns-digital-signage-player) and the [OptiSigns ProMax Player](https://shop.optisigns.com/products/optisigns-promax-signage-player) do more than play your content. This article covers the advanced tools: scheduled software updates, the device's About screen and network settings, the system terminal, SSH and a factory reset. For the player's everyday features, see [OptiSigns Pro Digital Signage Player](https://support.optisigns.com/hc/en-us/articles/32272215514131).

---

## What You'll Need

- An OptiSigns Gen 3 Pro Player or ProMax Player running version **5.6.33** or later. If you don't see an option described here, update the player first (see [OTA Updates](#OTAUpdates)).
- A paired screen that is online, for anything you do from the OptiSigns portal.
- For the system terminal: **Enable Remote Command** turned on for your account (see [Open the System Terminal](#OpenTheSystemTerminal)).
- For the Device Log, a USB drive or microSD card. For a factory reset, a USB keyboard.

---

## OTA Updates

The Pro Player gets security patches, platform improvements and new features through over-the-air (OTA) updates. It checks for an update once a week, at a day and time you choose, and downloads it automatically when it is connected to the internet.

On the player itself, the OTA settings let you turn **Enable Device OTA Update** and **Reset device after OTA** on or off, and pick the hour, minute and day of the check.

![Pro Player OTA settings with Enable Device OTA Update and Reset device after OTA on, and hour, minute and day pickers](https://support.optisigns.com/hc/article_attachments/58344248674707)

### Set the OTA Update Time From the Portal

To change the schedule from the portal, go to **Screens**, click **Edit** on the screen, and open the **Advanced** section. Click the down arrow at the end of the row of green command buttons and choose **OTA Update**.

![Edit Screen Advanced section with the more commands menu open and OTA Update highlighted](https://support.optisigns.com/hc/article_attachments/58344255573011)

The same menu also holds **Refresh & Relaunch**, **Send HDMI CEC**, **Send RS232**, **Storage Details**, **Install OptiSigns Versions** and **Disable Auto Update** (or **Enable Auto Update**). The commands listed depend on the device.

The **OTA Update** window opens.

![OTA Update window with Channel, Day, Time of Day, Restart after OTA, Manual Update, Check for update and Save](https://support.optisigns.com/hc/article_attachments/58344255574675)

- **Channel** - Which builds the player installs.
- **Latest Stable** - The default, recommended for every screen.
- **Beta Test** - Pre-release builds, for testing new features early.
- **Day** - The day of the week the player checks for an update.
- **Time of Day** - The time of the check.
- **Restart after OTA** - Restart the player automatically once an update is installed.

![OTA Update Channel list open with Latest Stable selected and Beta Test below it](https://support.optisigns.com/hc/article_attachments/58344255581203)

Click **Save** to keep your schedule. Click **Check for update** to make the player look for an update right away, or **Manual Update** to open the instructions for reimaging the player by hand.

### Force an OTA Update

If the player missed its update window, for example because it was off or offline, you can tell it to check for an update now. **Check for update** in the **OTA Update** window does this for one screen. To do it with a remote command, for one or more players at once, go to **Screens**, click the three-dot button and choose **Execute Remote Commands**.

![Screens page three-dot menu open with Execute Remote Commands highlighted](https://support.optisigns.com/hc/article_attachments/58344248684435)

|  |
| --- |
| **NOTE** |
| **Execute Remote Commands** appears only once **Enable Remote Command** is turned on for your account. See [Turn On Remote Commands](#TurnOnRemoteCommands). |

In **Screens**, pick the screen paired with your Pro Player. Type **forceOTA** in the **Command** box and click **Submit**.

![Execute Remote Commands window with the Command box highlighted and forceOTA shown as Executed in the history](https://support.optisigns.com/hc/article_attachments/58344248687635)

After a few seconds, the command shows **Executed** under **History / Execution status**. The player has received it and starts downloading any available update.

|  |
| --- |
| **NOTE** |
| The player must be connected to the internet to receive a command. |

---

## The About Screen

The **About** screen on the player shows its details and a few more options. Open it from the player's side menu.

![Pro Player About screen with version and device info, and Reboot, Device Log, WiFi Setup and Advanced Settings](https://support.optisigns.com/hc/article_attachments/58344255590419)

It shows everything from the name of the screen and the software version to whether the player is online and how much storage is used. At the bottom are these options:

- **Reboot** - Restart the player.
- **Device Log** - Save the player's log to a USB drive or microSD card.
- **WiFi Setup** - Change the Wi-Fi settings, the same way as during the first setup.
- **Advanced Settings** - Network and access settings, described below.

### Device Log

Plug a USB drive or microSD card into the Pro Player, then select **Device Log**. The player saves its log to the drive as a zip file and confirms where it went.

![Pro Player message confirming the device log was exported to a zip file](https://support.optisigns.com/hc/article_attachments/58344255591827)

Send the zip file to [support@optisigns.com](mailto:support@optisigns.com) when our team asks for it.

### Advanced Settings

**Advanced Settings** has the player's **Hostname** and switches for **Network Proxy**, **NTP**, **On-screen Keyboard**, **SSH**, **Static WLAN IP**, **Static ETH IP** and **802.1x Ethernet**.

![Pro Player Advanced Settings with Hostname and switches for proxy, NTP, keyboard, SSH, static IP and 802.1x](https://support.optisigns.com/hc/article_attachments/58344255597331)

Turning a switch on shows its settings below.

![Advanced Settings fields for certificate, NTP server, Wi-Fi SSH IP and port, proxy, keyboard layout and WLAN static IP](https://support.optisigns.com/hc/article_attachments/58344248693651)

- **Certificate File** - Install a root certificate so the player can show an internal website. The file must be on a drive attached to the player. See [How to Install a Root Certificate and Display an Internal Website on Screens](https://support.optisigns.com/hc/en-us/articles/35184720136595).
- **NTP Server** - The Network Time Protocol server the player sets its clock from.
- **Wifi SSH IP** and **Port** - The address and port to connect to over SSH. Shown when **SSH** is on.
- **Network Proxy** and **Port** - The proxy server the player uses to reach the internet.
- **KeyBoard Layout** - The layout of the on-screen keyboard. The default is US.
- **Static IP** - A fixed address for Wi-Fi (**WLAN**) or Ethernet (**ETH**), with these fields:
- **IP Address** - The fixed address of the player.
- **Default Gateway** - The address of your router.
- **Subnet Mask** - Usually 255.255.255.0.
- **DNS Server** - The DNS server the player uses.

With **802.1x Ethernet** on, three more fields appear for an enterprise Ethernet network.

![802.1x UserName, Password and Certificate fields with Browse, Cancel and OK](https://support.optisigns.com/hc/article_attachments/58344248698515)

- **802.1x UserName** - The user name for the network.
- **802.1x Password** - The password for the network.
- **802.1x Certificate** - The certificate for the network. The file must be on a drive attached to the player.

---

## Open the System Terminal

The Pro Player has a system terminal for typing commands on the device. You open it on the screen from the OptiSigns portal with a remote command.

### Turn On Remote Commands

Remote commands are off by default. Go to [Preferences](https://app.optisigns.com/app/s/preference-settings) and check **Enable Remote Command**. For security, only the account's Super Admin sees this setting.

![Preferences page with the Enable Remote Command checkbox highlighted](https://support.optisigns.com/hc/article_attachments/58344255605267)

### Send the showTerminal Command

Go to **Screens**, click the three-dot button and choose **Execute Remote Commands**. Pick the screen paired with your Pro Player, type **showTerminal** in the **Command** box and click **Submit**.

When the command shows **Executed** under **History / Execution status**, the terminal is open on the player's screen and ready to use.

![History / Execution status listing showTerminal and forceOTA sent to a Pro Player, both Executed](https://support.optisigns.com/hc/article_attachments/58344248701075)

---

## Connect to the Player With SSH

You can also connect to the Pro Player from another computer over SSH. First, on the player, open **Advanced Settings** and turn on **SSH**.

![Pro Player Advanced Settings with the SSH switch turned on](https://support.optisigns.com/hc/article_attachments/58344255608723)

The player shows its **Wifi SSH IP** and **Port**. The port is **3000** by default, and you can change it.

![Wifi SSH IP field with the Port set to 3000](https://support.optisigns.com/hc/article_attachments/58344248703379)

On the other computer, open a terminal and run this command, using the IP address and port the player shows:

```auto
ssh optisigns@<ip-address> -p <port>
```

When asked for the password, type **optisigns**. We strongly recommend changing it right away. Run:

```auto
passwd
```

Type the current password, then the new password twice.

![Terminal running passwd and asking for the current password and the new password twice](https://support.optisigns.com/hc/article_attachments/58344255612563)

|  |
| --- |
| **NOTE** |
| For security, SSH turns off by itself whenever the Pro Player restarts. Turn it on again in **Advanced Settings** when you need it. |

---

## Perform a Factory Reset

A factory reset erases the player and restores its original software. Connect a USB keyboard to the Pro Player and restart it. While it starts, tap the **Up arrow** key repeatedly until this menu appears.

![Pro Player boot menu listing Repair Device, Factory Reset, boot and Reboot Into Firmware Interface](https://support.optisigns.com/hc/article_attachments/58344255613203)

Select **Factory Reset**. The player asks for the admin password.

![Black console asking for the admin password to restore factory settings](https://support.optisigns.com/hc/article_attachments/58344248710931)

Type the admin password and press **Enter**.

|  |
| --- |
| **NOTE** |
| Nothing appears on screen while you type the password, but the player is receiving your keystrokes. |

The player restores its factory settings and shows its progress.

![Console showing RESTORE FACTORY and RESTORE SYSTEM progress messages](https://support.optisigns.com/hc/article_attachments/58344255614611)

When it finishes, the player restarts with its factory defaults.

---

## Contact Support

Visit the [OptiSigns Help Center](https://support.optisigns.com/hc/en-us) or contact [support@optisigns.com](mailto:support@optisigns.com) for additional help with your Pro or ProMax Player.

---

## Related Articles

- [ProPlayer](https://support.optisigns.com/hc/en-us/articles/32272215514131?ref=related)
- [ProMax](https://support.optisigns.com/hc/en-us/articles/38680194603155?ref=related)
- [OptiSigns Pro/ProMax Player Troubleshooting Guide](https://support.optisigns.com/hc/en-us/articles/40736654972563?ref=related)
- [Remotely Control and Command OptiSigns Devices](https://support.optisigns.com/hc/en-us/articles/360055486554?ref=related)
- [Update OptiSigns player on OptiSigns Pro Player (Gen 2) via script](https://support.optisigns.com/hc/en-us/articles/21449362442003?ref=related)
