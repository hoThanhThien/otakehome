---
title: "OptiSigns Meeting Viewer for Zoom"
slug: "optisigns-meeting-viewer-for-zoom-57946980891027"
article_id: "57946980891027"
source_url: "https://support.optisigns.com/hc/en-us/articles/57946980891027-OptiSigns-Meeting-Viewer-for-Zoom"
updated_at: "2026-11-30T17:51:01Z"
---

# OptiSigns Meeting Viewer for Zoom

Article URL: https://support.optisigns.com/hc/en-us/articles/57946980891027-OptiSigns-Meeting-Viewer-for-Zoom

Last updated: 2026-11-30T17:51:01Z

### In this article, we'll teach you how to show a live Zoom meeting on your OptiSigns screens.

- [What You'll Need and How It Works](#WhatYoullNeed)
- [Adding the App](#AddingTheApp)
- [Using the App](#UsingTheApp)
- [Removing the App and Your Data](#RemovingTheApp)
- [Troubleshooting and FAQ](#Troubleshooting)

Put a live Zoom meeting on any screen: a town hall in the lobby, an all-hands in the break room, a training session in an overflow room. The screen joins the meeting on its own as a named guest and shows the speakers and shared content full screen.

---

## What You'll Need

- An OptiSigns [**Standard** plan or higher](https://www.optisigns.com/pricing).
- A screen running a supported player.
- The invite link of a Zoom meeting. You don't need to be the host, but the host must let guests join (see [Troubleshooting](#Troubleshooting)).

### Supported Players

Joining a live meeting needs a player with a modern browser engine:

- **OptiSigns ProPlayer** — supported.
- **Recent Android players** — supported.
- **Older streaming sticks** — cannot join a live meeting. The screen shows *"This screen can't join live meetings — use Livestream mode"*. On these screens, use the **Livestream** option described below.

---

## How It Works

OptiSigns Meeting Viewer for Zoom lets an OptiSigns screen join a Zoom meeting as a **view-only guest**. You paste the meeting's invite link into OptiSigns, choose the name the screen will show in the participant list, and assign the app to a screen like any other content. When the screen plays the app, it joins the meeting and shows it full screen.

In the OptiSigns portal, the app is listed as **Zoom Meeting**.

What the screen does in a meeting:

- **Watches and listens only.** The screen never turns on a microphone or camera and does not send audio or video to the meeting. It cannot chat, react, or share.
- **Joins as a guest.** It does not sign in to a Zoom account, and you do not connect your Zoom account to OptiSigns. The meeting host stays in control: the waiting room, passcode and removal all work as they do for any other guest.
- **Shows up by name.** The host and other participants see the screen in the participant list under the name you choose.

|  |
| --- |
| **IMPORTANT** |
| This version joins Zoom **meetings** only. Zoom **webinars** and meetings that require registration are not supported. Use a regular meeting invite link. |

OptiSigns does not record meetings, and it does not store the audio or video of a meeting.

---

## Adding the App

In the OptiSigns portal, go to **Files/Assets**, click **Apps**, and choose **Zoom Meeting**.

![Add App dialog searched for Zoom, with the Zoom Meeting app highlighted](https://support.optisigns.com/hc/article_attachments/57946986678931)

### Meeting Link and Passcode

In **Name**, give the asset a name. This is the name you'll see in your Assets list.

Leave **Source** set to **Zoom meeting (join live)**.

In **Meeting link**, paste the Zoom invite link. OptiSigns reads the meeting number and passcode from the link.

When you click out of the field, OptiSigns checks the link and tells you what it found, for example *"Meeting 812 3456 7890 · passcode found in link"*. You can also click **Check meeting link** at any time.

![Zoom Meeting form with a meeting link pasted and the note that the passcode was found in the link](https://support.optisigns.com/hc/article_attachments/57946972417043)

**Meeting passcode** is optional. You only need it when:

- the link has no passcode in it, or
- the check reports that the link carries an **encrypted passcode**. In that case, type the numeric meeting passcode from the Zoom invite.

The passcode is stored encrypted. When you reopen the asset, the saved passcode is filled in; click the eye icon to show it. To remove it, turn on **Clear saved passcode**. If you change the link to a different meeting, the old saved passcode is cleared automatically.

### Name Shown in the Meeting

Under **Name shown in the meeting**, choose:

- **Screen name** - The screen joins under its OptiSigns screen name, on players that report it. Otherwise it joins under the **Custom name** (*OptiSigns Screen* by default).
- **Custom** - The screen joins under the name you type in **Custom name** (up to 64 characters), for example *Lobby Display*.

Pick a name the host will recognize, so they know who to admit from the waiting room.

### When the Screen Joins

**Join automatically** is on by default:

- **On** - The screen joins as soon as it starts playing the asset, and leaves when it stops. Use this with a schedule so nobody needs to touch the screen.
- **Off** - The screen opens the app and shows *"Waiting for Join now"* until you click **Join now** in the portal. See [Using the App](#UsingTheApp).

### Optional Settings

- **Fallback image** - An image from your Assets shown whenever the meeting or stream is not live, for example before the meeting starts.

Under **Advanced**:

- **Hide meeting header** - Hides Zoom's top bar. On by default.
- **Hide meeting toolbar** - Hides Zoom's bottom toolbar. On by default.
- **Default view** - **Speaker** (the active speaker fills the screen) or **Gallery** (a grid of participants).
- **HD video (720p)** - On by default. Turn it off on low-power devices.

![The Advanced section with Hide meeting header, Hide meeting toolbar, Default view and HD video](https://support.optisigns.com/hc/article_attachments/57947971347731)

### Save and Assign to a Screen

Click **Save**. The asset appears in your Assets list. Assign it to a screen, add it to a playlist, or schedule it, like any other asset.

|  |
| --- |
| **NOTE** |
| The preview in **Push To Screens** does not join the meeting. It shows a card that says *"Preview only. Push to a screen to join or view the meeting."* The meeting only appears on a real screen. |

If the screen doesn't join the meeting, see [Troubleshooting and FAQ](#Troubleshooting).

![The Push To Screens preview showing the Zoom meeting placeholder card](https://support.optisigns.com/hc/article_attachments/57947924996755)

---

## Using the App

### Joining and Leaving

- With **Join automatically** on, the screen joins when it starts playing the asset and leaves when the asset stops playing, for example when the schedule moves on to the next item.
- To join or leave by hand, open the saved asset in the portal. Click **Join now** to make every screen playing this asset join the meeting, and **Leave now** to make them leave. Screens react within about 8 seconds. These buttons appear once the asset is saved, and they work whether **Join automatically** is on or off.

![Join automatically turned off, showing the Join now and Leave now buttons](https://support.optisigns.com/hc/article_attachments/57947004055315)

### What the Screen Shows

The screen shows the meeting full screen, with your fallback image and a short message whenever it is not in the meeting:

- *"Connecting to the meeting…"* - The screen is joining.
- *"Waiting for the host to start"* - The meeting hasn't started yet. The screen joins when the host starts it.
- *"Waiting to be admitted"* - The meeting has a waiting room. The host needs to admit the screen, listed under the name you chose.
- *"Waiting for Join now"* - **Join automatically** is off. Click **Join now** in the portal.
- *"Meeting ended"* - The host ended the meeting.
- *"You left the meeting"* - Someone clicked **Leave now** in the portal. Click **Join now** to rejoin.

![A screen in a Zoom meeting in Speaker view, joined as the guest OptiSigns Test](https://support.optisigns.com/hc/article_attachments/57946968067603)

### Passcodes and Waiting Rooms

The screen joins with the passcode from the link, or the one you typed in **Meeting passcode**. If the meeting has a waiting room, the screen waits there until the host admits it, just like any other guest.

### Recorded Meetings

If the host records the meeting, Zoom shows its recording notice to every participant, including the screen. The screen itself never records.

### Livestream Option

If a screen can't join a live meeting (for example an older streaming stick), or you'd rather broadcast than join, set **Source** to **Livestream (YouTube / HLS)** and paste a **Livestream link**: an unlisted YouTube Live link or an HLS (`.m3u8`) URL. Zoom can stream a meeting to YouTube Live from the host's meeting controls.

![Source set to Livestream with a YouTube Live link in the Livestream link field](https://support.optisigns.com/hc/article_attachments/57947956846739)

For an HLS link, until the stream starts the screen shows your fallback image and *"The livestream hasn't started"*, and checks again every 30 seconds. For a YouTube link, YouTube's own waiting screen shows until the stream goes live.

---

## Removing the App

To remove the app, delete the Zoom Meeting asset in OptiSigns: in **Files/Assets**, select the asset and delete it. Any screen playing it leaves the meeting.

There is nothing to uninstall in Zoom: the app does not connect to your Zoom account, so there is no Zoom Marketplace authorization to remove.

---

## What Happens to Your Data After Removal

When you delete the asset, OptiSigns deletes the meeting settings stored for it:

- the meeting link and meeting number,
- the saved meeting passcode,
- the name shown in the meeting,
- the livestream link, fallback image choice, and display settings.

OptiSigns never stores meeting audio, video, chat or recordings, so there is none to delete. Operational logs (for example, when a screen joined or failed to join) may be retained for security and service-integrity purposes, as described in the [OptiSigns Privacy Policy](https://www.optisigns.com/privacy-policy). For account-level deletion or data access requests, contact [support@optisigns.com](mailto:support@optisigns.com).

---

## Troubleshooting and FAQ

Here are a few of the more common issues our customers may face when using OptiSigns Meeting Viewer for Zoom, and how to solve them.

**The screen says "Waiting to be admitted".** The meeting has a waiting room. Ask the host to admit the screen from the participant list. Look for the name you set in **Name shown in the meeting**.

**The screen says "Waiting for the host to start".** The meeting hasn't started. The screen joins as soon as the host starts it. If you want guests to join before the host, turn on **Allow participants to join before host** in the meeting's Zoom settings.

**The screen says "Passcode missing or wrong".** Open the asset, type the correct numeric passcode in **Meeting passcode**, and click **Save**. The screen tries again with the new passcode. If the link carries an encrypted passcode, this field is required.

**The screen says "Meeting ended".** The host ended the meeting. With **Join automatically** on, the screen joins again the next time it plays the asset. With it off, click **Join now** when the meeting is running again.

**The screen says "The meeting doesn't allow this screen to join".** The meeting's settings block guests. Common causes are: the meeting only allows signed-in Zoom users, the meeting is locked or full, or the meeting uses end-to-end encryption. Ask the host to change the setting. The screen tries again every few minutes.

**The screen says "The host removed this screen — press Join now once the host restarts the meeting".** The host removed the screen from the meeting. It won't rejoin on its own: click **Join now** in the portal once the meeting is running again.

**The screen says "You left the meeting".** Someone clicked **Leave now** in the portal. Click **Join now** to rejoin.

**The screen says "Meeting not found or ended — check the meeting link".** Zoom can't find a running meeting for this link. Check that the link is correct and the meeting hasn't ended, then open the asset, paste the right link, and click **Save**.

**The screen says "This screen can't join live meetings — use Livestream mode".** The player can't run live meetings. Use a ProPlayer or a recent Android player, or switch the asset to **Livestream (YouTube / HLS)**.

**The screen says "Reconnecting…".** The screen lost its connection. It retries automatically. Check the screen's internet connection if it stays on this message.

**The screen says "Audio blocked on this device".** The meeting is on screen but the player blocked sound. Check the player's volume and audio output.

**The screen says "Reconfigure this app in OptiSigns".** The asset has no usable meeting settings. This happens with an asset made with the earlier Zoom app, or when the link has no meeting number in it, such as a Personal Meeting ID link (`zoom.us/my/…`) or a registration link. Open the asset, paste a regular meeting invite link, and click **Save**.

**The link check says the link is a webinar or a registration link.** This version joins meetings only. Paste a regular meeting invite link instead.

**Does OptiSigns access my Zoom account?** No. The app does not connect to your Zoom account and requests no access to your meetings, recordings, contacts or chat. The screen joins only the meeting whose link you paste, as a guest.

**Can the screen be heard or seen in the meeting?** No. It never turns on a microphone or camera.

**Can I duplicate a Zoom Meeting asset?** Yes. The copy keeps all the settings, including the saved passcode.

**Can I show the same meeting on several screens?** Yes. Assign the same asset to each screen. Each screen joins as its own guest.

---

## Contact Support

Visit the [OptiSigns Help Center](https://support.optisigns.com/hc/en-us) or contact [support@optisigns.com](mailto:support@optisigns.com) for additional help with the app, or to report a security issue.

---

## Related Articles

- [Assign content to your screens](https://support.optisigns.com/hc/en-us/articles/360016375153?ref=related)
- [How to use YouTube Live with OptiSigns](https://support.optisigns.com/hc/en-us/articles/1500002131621?ref=related)
- [Connect Zoom Rooms to OptiSigns Digital Signage](https://support.optisigns.com/hc/en-us/articles/52069065128723?ref=related)
- [OptiSigns Digital Signage App for Zoom — Adding, Using, and Removing the App](https://support.optisigns.com/hc/en-us/articles/52523606879251?ref=related)
