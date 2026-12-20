---
title: "How to Set Up and Manage OptiSigns on Amazon FireTV and Firesticks"
slug: "how-to-set-up-and-manage-optisigns-on-amazon-firetv-and-firesticks-360016174554"
article_id: "360016174554"
source_url: "https://support.optisigns.com/hc/en-us/articles/360016174554-How-to-Set-Up-and-Manage-OptiSigns-on-Amazon-FireTV-and-Firesticks"
updated_at: "2026-12-09T17:39:58Z"
---

# How to Set Up and Manage OptiSigns on Amazon FireTV and Firesticks

Article URL: https://support.optisigns.com/hc/en-us/articles/360016174554-How-to-Set-Up-and-Manage-OptiSigns-on-Amazon-FireTV-and-Firesticks

Last updated: 2026-12-09T17:39:58Z

### In this article, we'll set up OptiSigns on an Amazon Fire TV or Fire TV Stick, pair it with your account, and look after the device from its own Settings menu.

- [Which Devices Work and What You'll Need](#WhichFireTVDevicesWorkWithOptiSigns)
- [Set Up Your Fire TV and Install OptiSigns](#SettingUpYourFireTV)
- [Pairing Your Fire TV with OptiSigns](#PairingYourFireTVWithOptiSigns)
- [Managing Your Fire TV](#ManagingYourFireTV)
- [Troubleshooting](#Troubleshooting)

Turn a TV with an Amazon Fire TV Stick into a digital sign. Install the OptiSigns app on the Fire TV, pair it with your account, and manage what it shows from the OptiSigns portal.

This article also covers the Fire TV settings that keep OptiSigns running smoothly, from clearing the app's cache to a full factory reset.

|  |
| --- |
| **IMPORTANT** |
| As of February 2024, because of changes Amazon made to its operating system, Fire OS is no longer recommended for digital signage. The OptiSigns portal shows the same notice on Fire TV screens. For details, see the [Amazon TV / FireStick Troubleshooting Guide](https://support.optisigns.com/hc/en-us/articles/27463953562899). For a new screen, consider the [OptiSigns Android Stick Player](https://links.optisigns.com/szzk) or an [Amazon Signage Stick](https://support.optisigns.com/hc/en-us/articles/34087061669523). |

---

## Which Fire TV Devices Work with OptiSigns?

OptiSigns runs on Fire TV devices with either of Amazon's two operating systems. What differs is whether OptiSigns can start by itself when the device powers on.

- **Fire OS** - The OptiSigns app installs and runs on Fire TV Sticks and TVs with Fire TV built in. On older devices, OptiSigns can start automatically when the device powers on.
- **Fire OS 8** - Since October 2024, [Amazon no longer lets apps start automatically](https://www.aftvnews.com/amazon-blocks-long-running-fire-tv-capability-breaking-popular-apps-with-no-warning-and-giving-developers-the-runaround/) on Fire OS 8 devices, such as the current Fire TV Stick 4K, the Fire TV Stick 4K Max and many TVs with Fire TV built in. After a restart, open OptiSigns by hand. If you are comfortable with ADB commands, see [How to Enable Auto-Start on FireOS 8 Devices](https://support.optisigns.com/hc/en-us/articles/23274673797139).
- **Vega OS** - Newer devices such as the Fire TV Stick 4K Select run Vega OS. OptiSigns works on them, but open it by hand each time the device starts. Keep each Playlist under 2 GB, because larger Playlists may cause performance issues on these devices.

---

## What You'll Need

- An OptiSigns account on a paid plan or a free trial. The Free Plan doesn't support Fire TV devices.
- An Amazon Fire TV Stick or a TV with Fire TV built in.
- The power adapter and cable that came with your Fire TV.
- A Wi-Fi connection and an Amazon account.
- A TV with a free HDMI port, if you're using a Fire TV Stick.

---

## Setting Up Your Fire TV

Plug the Fire TV Stick into your TV's HDMI port and connect it to power.

|  |
| --- |
| **NOTE** |
| Use the power adapter and cable that came with the Fire TV. It's tempting to power it from the TV's USB port, but a TV's USB port can't supply enough power to keep a Fire TV running reliably. |

![Hand plugging an Amazon Fire TV Stick into an HDMI port on the back of a TV](https://support.optisigns.com/hc/article_attachments/57143071744147)

Turn on the Fire TV and follow the on-screen instructions to connect to Wi-Fi and sign in with your Amazon account. The Fire TV needs an internet connection to work.

### Installing the OptiSigns App

On the Fire TV home screen, go to **Find** and select **Search**.

![Fire TV home screen with Find selected and the Search tile highlighted](https://support.optisigns.com/hc/article_attachments/57143071745939)

Type **OptiSigns**. Fire TV search can be fiddly while you type, so once you've entered the name, press down on the remote until **Optisigns** is highlighted, then select it.

![Fire TV on-screen keyboard with Optisigns typed and the Optisigns search suggestion below](https://support.optisigns.com/hc/article_attachments/57143088510099)

Select **Download** on the **OptiSigns Digital Signage** app.

![OptiSigns Digital Signage app page in the Amazon Appstore with the Download button highlighted](https://support.optisigns.com/hc/article_attachments/57143088511763)

Once the app is installed, open it. If it asks whether to start automatically when the device starts up, select **Yes**.

---

## Pairing Your Fire TV with OptiSigns

When the app opens, it shows a pairing code. Keep this code on the screen.

![OptiSigns pairing screen on the TV showing a six-character pair code and app.optisigns.com](https://support.optisigns.com/hc/article_attachments/57143088512147)

On your computer, go to [app.optisigns.com](https://app.optisigns.com/) and log in. If you don't have an account yet, click **Create Account**. You can also log in with Google, Microsoft, Facebook or SSO.

![OptiSigns Log in to your account page with Google, Microsoft, Facebook and SSO options](https://support.optisigns.com/hc/article_attachments/58422550012819)

On the **Screens** page, click **Add Screen**.

![Screens page toolbar with an arrow on the Add Screen button](https://support.optisigns.com/hc/article_attachments/58422564663955)

Type the pairing code shown on your TV in **Pair code**, then click **Pair**.

![Add Screen dialog with a pair code entered and an arrow on the Pair button](https://support.optisigns.com/hc/article_attachments/58422564665107)

|  |
| --- |
| **NOTE** |
| Pairing codes are case-sensitive, and the portal enters them in capitals. If the code on your TV has lowercase letters, select **Use lowercase pairing code** and type it exactly as shown. |

The TV now shows **Paired**, and you're ready to assign content.

![TV screen showing Paired after the Fire TV was paired with OptiSigns](https://support.optisigns.com/hc/article_attachments/57143088514323)

To get content onto your new screen, see:

- [How to Upload & Manage Your Files/ Assets](https://support.optisigns.com/hc/en-us/articles/360016247974)
- [How to Create & Use Playlists](https://support.optisigns.com/hc/en-us/articles/28295104605843)
- [Creating and Using Schedules with OptiSigns](https://support.optisigns.com/hc/en-us/articles/360016981853)

---

## Managing Your Fire TV

Everything in this section starts from the Fire TV's **Settings**. Press **Home** on the remote, then select the gear icon at the right of the menu bar. The pictures show Fire OS; menus on Vega OS devices may look different.

![Fire TV home screen with the Settings gear icon highlighted at the right of the menu bar](https://support.optisigns.com/hc/article_attachments/58422550024595)

### Keep OptiSigns Running

A Fire TV can pause OptiSigns after 4 hours without a button press and ask "Are you still watching?". To stop it, turn off **Still Watching**.

In **Settings**, select **Preferences**.

![Fire TV Settings with the Preferences tile highlighted](https://support.optisigns.com/hc/article_attachments/58422550026515)

Select **Data Usage Monitoring**.

![Fire TV Preferences menu with Data Usage Monitoring highlighted](https://support.optisigns.com/hc/article_attachments/58422564669971)

Select **Still Watching** to turn it **OFF**.

![Data Usage Monitoring menu with Still Watching set to OFF](https://support.optisigns.com/hc/article_attachments/58422564673043)

Open OptiSigns again. It won't be interrupted by the prompt anymore.

### Allow OptiSigns to Use Storage

OptiSigns downloads your images and videos to the device before playing them. If it isn't allowed to use the Fire TV's storage, your screen can stay black.

In **Settings**, select **Applications**.

![Fire TV Settings with the Applications tile highlighted](https://support.optisigns.com/hc/article_attachments/58422564675219)

Select **Manage Installed Applications**.

![Fire TV Applications menu with Manage Installed Applications highlighted](https://support.optisigns.com/hc/article_attachments/58422550033811)

Select **OptiSigns**.

![Manage Installed Applications list with OptiSigns highlighted](https://support.optisigns.com/hc/article_attachments/58422550038291)

Select **Permissions**.

![OptiSigns app menu on Fire TV with Permissions highlighted](https://support.optisigns.com/hc/article_attachments/58422564679699)

If **Storage** is set to **DENY**, select it to change it to **ALLOW**.

![OptiSigns Permissions menu with Storage set to ALLOW](https://support.optisigns.com/hc/article_attachments/58422564683923)

Open OptiSigns again, and your content will start playing.

### Clear the OptiSigns App's Cache or Data

If OptiSigns is slow or not working correctly, its cached data may be corrupted or too large. Clearing the cache usually fixes it.

In **Settings**, go to **Applications** > **Manage Installed Applications** > **OptiSigns**, as in the steps above. Select **Clear cache**.

![OptiSigns app menu on Fire TV with Clear cache highlighted](https://support.optisigns.com/hc/article_attachments/58422550042003)

If the app still doesn't work correctly, come back to the same menu and select **Clear data**. This removes the app's downloaded content too, so it downloads everything again.

![OptiSigns app menu on Fire TV with Clear data highlighted](https://support.optisigns.com/hc/article_attachments/58422564687635)

|  |
| --- |
| **NOTE** |
| If OptiSigns still doesn't work after clearing its data, [Reinstall the OptiSigns App](#ReinstallTheOptiSignsApp). As a last resort, [Factory Reset Your Fire TV](#FactoryResetYourFireTV). |

### Turn On Automatic App Updates

The Fire TV keeps OptiSigns up to date by itself, as long as automatic updates are on. They are on by default.

To check, go to **Settings** > **Applications** and select **Appstore**.

![Fire TV Applications menu with Appstore highlighted](https://support.optisigns.com/hc/article_attachments/58422550045587)

Make sure **Automatic Updates** is **ON**. If it isn't, select it to turn it on.

![Fire TV Appstore settings with Automatic Updates set to ON](https://support.optisigns.com/hc/article_attachments/58422550046611)

### Update Fire OS

If apps such as weather or social media don't display correctly, the Fire TV's own software may be out of date.

In **Settings**, select **My Fire TV**.

![Fire TV Settings with the My Fire TV tile highlighted](https://support.optisigns.com/hc/article_attachments/58422550048019)

Select **About**.

![My Fire TV menu with About highlighted](https://support.optisigns.com/hc/article_attachments/58422564697363)

Select **Install Update**. If there's no update waiting, this option reads **Check for Updates** instead.

![Fire TV About menu with Install Update highlighted and a message that an update is available](https://support.optisigns.com/hc/article_attachments/58422550051475)

The update downloads and installs, then the Fire TV restarts by itself. If it doesn't restart, press and hold **Select** and **Play/Pause** on the remote together for 5 seconds.

### Change the Time Zone

If your Schedules start or end at the wrong time, check the Fire TV's time zone.

In **Settings**, select **Preferences**, then **Time Zone**.

![Fire TV Preferences menu with Time Zone highlighted](https://support.optisigns.com/hc/article_attachments/58422550052371)

Select **Time Zone** again.

![Fire TV Time Zone menu with Time Zone highlighted and the current time zone shown](https://support.optisigns.com/hc/article_attachments/58422550053907)

Select your region, then your time zone. The Fire TV sets its clock from your choice.

![Fire TV list of time zone regions with North America highlighted](https://support.optisigns.com/hc/article_attachments/58422550055571)

### Reinstall the OptiSigns App

Reinstalling OptiSigns is a common fix when the app keeps misbehaving.

In **Settings**, go to **Applications** > **Manage Installed Applications** > **OptiSigns**, as in the steps above. Select **Uninstall**.

![OptiSigns app menu on Fire TV with Uninstall highlighted](https://support.optisigns.com/hc/article_attachments/58422564702611)

Select **Uninstall** again to confirm.

![Fire TV confirmation asking whether to uninstall OptiSigns, with Uninstall highlighted](https://support.optisigns.com/hc/article_attachments/58422550060563)

Then install the app again from the Appstore, as in [Installing the OptiSigns App](#InstallingTheOptiSignsApp) above. If the TV shows a pairing code when the app opens, pair it again as in [Pairing Your Fire TV with OptiSigns](#PairingYourFireTVWithOptiSigns).

### Install the OptiSigns App from an APK File

We strongly recommend installing OptiSigns from the Amazon Appstore, so Amazon keeps it up to date for you. If you can't use the Appstore on a Fire OS device, you can install the app file (APK) directly.

In **Settings**, select **My Fire TV**, then **Developer options**.

![My Fire TV menu with Developer options highlighted](https://support.optisigns.com/hc/article_attachments/58422550062483)

Select **Apps from Unknown Sources**.

![Fire TV Developer options with Apps from Unknown Sources highlighted and set to OFF](https://support.optisigns.com/hc/article_attachments/58422564705171)

Select **Turn On** to accept the warning.

![Fire TV warning about apps from unknown sources with the Turn On button highlighted](https://support.optisigns.com/hc/article_attachments/58422564707859)

From the Appstore, install the free **Downloader** app.

![Downloader app page in the Amazon Appstore with the Get button](https://support.optisigns.com/hc/article_attachments/58422550067091)

Open **Downloader** and enter **https://links.optisigns.com/fireos**. When the file has downloaded, select **Install**. OptiSigns then appears with your other apps on the Fire TV home screen.

### Factory Reset Your Fire TV

If nothing else has worked, a factory reset returns the Fire TV to the state it left the factory in.

|  |
| --- |
| **IMPORTANT** |
| A factory reset deletes all of your apps, data and settings, including your Amazon sign-in. You'll need to set up the Fire TV, install OptiSigns and pair it again. |

In **Settings**, select **My Fire TV**, then **Reset to Factory Defaults**.

![My Fire TV menu with Reset to Factory Defaults highlighted](https://support.optisigns.com/hc/article_attachments/58422550069395)

Select **Reset**. The reset takes a few minutes.

![Fire TV confirmation to reset to factory defaults with the Reset button highlighted](https://support.optisigns.com/hc/article_attachments/58422564713363)

### Connecting a Keyboard and Mouse

To sign in to content behind a login, such as a Jira board or a Power BI or Tableau dashboard, you need to type on the Fire TV. Pair a [Bluetooth keyboard](https://www.amazon.com/Logitech-Illuminated-Living-Room-Keyboard-Touchpad/dp/B00ZOPVSKW/), or use a [USB hub adapter](https://www.amazon.com/gp/product/B00LTHBCNM/) to connect a wired or wireless USB keyboard and mouse.

![USB hub adapter with ports labeled for a wired keyboard, a wired mouse, a power cable and the Fire TV Stick](https://support.optisigns.com/hc/article_attachments/58422564713747)

|  |
| --- |
| **NOTE** |
| Set the switch on the USB hub adapter to **OTG**. |

### Restarting OptiSigns Remotely

If you're not on site, you can check whether a Fire TV is on and restart OptiSigns from your phone with the Amazon Fire TV app, available for iPhone and Android.

Set this up while you're on site:

- The Fire TV must be signed in to your Amazon account.
- Sign in to the Fire TV app on your phone with the same Amazon account.
- Write down each device's name, so you know which is which.

The app lists the Fire TVs it can reach. If a device isn't listed, it's powered off or has lost its Wi-Fi connection.

![Fire TV phone app listing the Fire TV devices available to connect to](https://support.optisigns.com/hc/article_attachments/58422564715411)

To restart OptiSigns, select the Fire TV in the list. Press **Back** to close OptiSigns, then open your apps list.

![Fire TV phone remote with arrows pointing to the Back button and the apps button](https://support.optisigns.com/hc/article_attachments/58422550073235)

Select **OptiSigns** to open it again.

![Fire TV phone app showing Your Apps & Games with an arrow pointing to the OptiSigns app](https://support.optisigns.com/hc/article_attachments/58422550076819)

---

## Troubleshooting

Here are a few of the more common issues our customers may face when using OptiSigns on a Fire TV, and how to solve them. For black screens, network problems and power issues, also see the [Amazon TV / FireStick Troubleshooting Guide](https://support.optisigns.com/hc/en-us/articles/27463953562899).

#### "Free Plan Does Not Support Amazon Fire TV" When Pairing

The Free Plan doesn't support Fire TV devices. Upgrade to a paid plan or start a free trial, then pair the Fire TV again.

#### OptiSigns Doesn't Start After the Fire TV Restarts

On Fire OS 8 and Vega OS devices, apps can't start by themselves. Open OptiSigns from your apps list. On Fire OS 8, see [How to Enable Auto-Start on FireOS 8 Devices](https://support.optisigns.com/hc/en-us/articles/23274673797139).

#### "Are You Still Watching?" Appears, or OptiSigns Stops After 4 Hours

Turn off **Still Watching**. See [Keep OptiSigns Running](#KeepOptiSignsRunning).

#### The Screen Stays Black

Allow OptiSigns to use the Fire TV's storage. See [Allow OptiSigns to Use Storage](#AllowOptiSignsToUseStorage).

#### The Screen Says a Playlist Exceeds the 2 GB Limit

On Vega OS devices, keep each Playlist under 2 GB. Remove or shorten large videos, or split the content across more than one Playlist.

#### Schedules Start or End at the Wrong Time

Check the Fire TV's time zone. See [Change the Time Zone](#ChangeTheTimeZone).

#### OptiSigns Is Slow or Stops Working

Work through these in order, checking after each one: [Clear the OptiSigns App's Cache or Data](#ClearTheOptiSignsAppsCacheOrData), then [Reinstall the OptiSigns App](#ReinstallTheOptiSignsApp), and finally [Factory Reset Your Fire TV](#FactoryResetYourFireTV).

---

## Contact Support

Visit the [OptiSigns Help Center](https://support.optisigns.com/hc/en-us) or contact [support@optisigns.com](mailto:support@optisigns.com) for additional help with Fire TV devices.

---

## Related Articles

- [Amazon TV / FireStick Troubleshooting Guide](https://support.optisigns.com/hc/en-us/articles/27463953562899?ref=related)
- [How to enable auto-start on FireOS 8 devices like Amazon Fire TV Stick 4K Gen 2 (2023 model)](https://support.optisigns.com/hc/en-us/articles/23274673797139?ref=related)
- [Amazon Signage Devices: Signage Sticks and Signage Displays](https://support.optisigns.com/hc/en-us/articles/34087061669523?ref=related)
- [Set Up, Add, or Unpair a Screen](https://support.optisigns.com/hc/en-us/articles/360016374813?ref=related)
- [What hardware and devices are supported?](https://support.optisigns.com/hc/en-us/articles/360021855653?ref=related)
