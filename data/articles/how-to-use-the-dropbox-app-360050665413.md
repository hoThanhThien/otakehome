---
title: "How to Use the Dropbox App"
slug: "how-to-use-the-dropbox-app-360050665413"
article_id: "360050665413"
source_url: "https://support.optisigns.com/hc/en-us/articles/360050665413-How-to-Use-the-Dropbox-App"
updated_at: "2026-12-04T20:40:03Z"
---

# How to Use the Dropbox App

Article URL: https://support.optisigns.com/hc/en-us/articles/360050665413-How-to-Use-the-Dropbox-App

Last updated: 2026-12-04T20:40:03Z

### In this article, we'll show you how to play the files in a Dropbox folder on your OptiSigns screens.

- [What You'll Need and How It Works](#WhatYoullNeed)
- [Creating a Dropbox App](#CreatingADropboxApp)
- [Deploying a Dropbox App](#DeployingADropboxApp)
- [Managing Your Dropbox Accounts](#ManagingYourDropboxAccounts)
- [Supported Files, Limitations and Troubleshooting](#SupportedFilesAndLimitations)

With the Dropbox app, you can play the images, videos and documents in a Dropbox folder on your screens. When you add, change or remove a file in Dropbox, your screens update too, so your team can change what's on screen without signing in to OptiSigns.

---

## What You'll Need

- An OptiSigns account on the [**Standard Plan** or higher](https://www.optisigns.com/pricing)
- A Dropbox account that can open the folder you want to show. Personal, shared and Dropbox team folders all work.
- An [OptiSigns-enabled device](https://support.optisigns.com/hc/en-us/articles/360021855653)
- A screen, set up and paired with OptiSigns ([see our Getting Started guide](https://support.optisigns.com/hc/en-us/articles/18823504383891))

---

## How It Works

You connect a Dropbox account to OptiSigns once. After that, each Dropbox app you create points at one folder in that account and turns it into a playlist. OptiSigns copies the folder's files, picks up changes automatically, and runs a full sync on a schedule to catch anything it missed.

A connected Dropbox account can be kept to yourself or shared with your team, so teammates can create Dropbox apps from it without needing the Dropbox password.

---

## Creating a Dropbox App

From the OptiSigns portal, go to **Files/Assets** and select **Apps**.

![Files/Assets page with the Apps button highlighted in the left panel](https://support.optisigns.com/hc/article_attachments/58095961874323)

Search for **Dropbox** and select the **Dropbox** app.

![Add App dialog searched for Dropbox, with the Dropbox app card highlighted](https://support.optisigns.com/hc/article_attachments/58095961884819)

### Connecting Your Dropbox Account

The first time you use the app, click **Continue with Dropbox** under **Dropbox account**.

![New Dropbox app form with the Continue with Dropbox button highlighted](https://support.optisigns.com/hc/article_attachments/58095961885331)

Sign in to Dropbox and allow OptiSigns to access your Dropbox.

![Dropbox sign-in page for linking OptiSigns Digital Signage](https://support.optisigns.com/hc/article_attachments/360075537234)

OptiSigns will ask whether to share this Dropbox account with your team. If you share it, teammates can select and sync any folder the account can open. You can change this later in **Settings**, see [Managing Your Dropbox Accounts](#ManagingYourDropboxAccounts).

Once connected, the field reads **Authorized with Dropbox as** followed by your Dropbox account. If more than one Dropbox account is available to you, pick one from the **Dropbox account** list, or choose **Add another Dropbox account**.

### Choosing a Folder

The **Select a folder** window opens. Click a folder to choose it, or double-click it to open it and see what's inside. Use **Search folders** to find a folder by name, and the path at the top to go back up. When the folder you want is highlighted, click **Select**.

|  |
| --- |
| **NOTE** |
| The folder can't be changed once the app is saved. To show a different folder, create a new Dropbox app. |

### Filling In the Settings

The settings are grouped into sections. **Account & folder** is open, and the others expand when you click them.

**Account & folder**

- **Dropbox account** - The Dropbox account the app reads from.
- **Name** - The name of your Dropbox asset. This is for organizational purposes within OptiSigns only and will not display on your screens.
- **Folder** - The Dropbox folder you chose.
- **File types** - Which kinds of files to show. Choose any of **Images**, **Videos**, **PDF**, **PowerPoint**, **Word** and **Excel**. All of them are on by default, and files of a type you turn off are skipped.

![Dropbox app form showing the connected account, Name, Folder and the highlighted File types field](https://support.optisigns.com/hc/article_attachments/58095975828755)

**Playback**

- **Always play new files** - When on, a file added to the folder plays as soon as it syncs. When off, new files stay hidden until you show them in the asset's file list. On by default.
- **Duration for Image** - How long each image shows, in seconds. The default is **10**.
- **Default duration per page** - How long each page of a PDF, PowerPoint, Word or Excel file shows, in seconds. The default is **15**, and the minimum is **3**.
- **Max Video Duration** - The longest each video plays, in seconds. The default is **0**, which plays every video to the end. For example, at **60**, a 90-second video is cut off after 60 seconds, while a 45-second video plays in full.
- **Play order** - The order the files play in.
- **Name (A–Z)** - Alphabetical by file name. This is the default.
- **Name (Z–A)** - Reverse alphabetical.
- **Newest first** and **Oldest first** - By the date the file last changed in Dropbox.
- **Random** - Shuffled again each time the folder syncs.
- **Transition Effects** - The effect between each file. Choose from **None**, **Fade**, **Slide from Right**, **Slide from Left**, **Rotate In**, **Flip** or **Gallery**. The default is **Fade**.
- **Transition Speed** - How fast the transition plays: **Slow**, **Medium** or **Fast**. Hidden when **Transition Effects** is **None**.

![Playback section expanded, with the Play order field highlighted](https://support.optisigns.com/hc/article_attachments/58095961887251)

|  |
| --- |
| **TIP** |
| With **Play order** set to **Name (A–Z)**, you can control the order by renaming your files in Dropbox, for example by starting each name with **1**, **2**, **3**. |

![Dropbox folder with files numbered 1, 2 and 3 to set the playback order](https://support.optisigns.com/hc/article_attachments/360076677073)

**Scale Settings**

- **Scale Image**, **Scale Video** and **Scale Document** - How each kind of file fills the screen: **None**, **Fit**, **Stretch** or **Zoom**. Each defaults to **Fit**.

![Scale Settings section expanded, showing Scale Image, Scale Video and Scale Document set to Fit](https://support.optisigns.com/hc/article_attachments/58095975829523)

**Advanced**

- **Force Sync Interval** - How often, in hours, OptiSigns runs a full sync of your folder. Changes are normally picked up automatically, and this scheduled sync catches anything that was missed. The default is **12**, and you can set any value from **1** to **24**.

![Advanced section expanded, with the Force Sync Interval field highlighted](https://support.optisigns.com/hc/article_attachments/58095975831059)

Now hit **Save**. Your Dropbox app will appear in **Files/Assets**. Depending on how many files are in the folder, the first sync may take a moment, as every file is copied to OptiSigns.

### Checking and Refreshing a Sync

To see when the folder last synced, open the app again from **Files/Assets**. **Last change synced at** shows the time of the last sync, and **Last file synced** shows the file it picked up. To sync right away, click **Refresh Data**.

![Saved Dropbox app showing the sync notices, with the Refresh Data button highlighted](https://support.optisigns.com/hc/article_attachments/58095975832211)

---

## Deploying a Dropbox App

To push your Dropbox app to a screen, go to the **Screens** tab, then click **Edit** next to the screen you want to display it on.

![Screens list with the Edit button highlighted on a screen row](https://support.optisigns.com/hc/article_attachments/58095975832979)

The **Edit Screen** pop-up will appear. Under **Content Type**, choose **Asset**.

The **Select Asset** window will open. Search for your Dropbox app, click it, then hit **Select**.

![Select Asset window with the Dropbox app selected and the Select button highlighted](https://support.optisigns.com/hc/article_attachments/58095975834259)

Back in **Edit Screen**, hit **Save**. Your Dropbox files will now play on your screen.

Your Dropbox app can also be displayed in a Playlist or Schedule, or as one zone of a [Split Screen](https://support.optisigns.com/hc/en-us/articles/360026559573).

---

## Managing Your Dropbox Accounts

Every Dropbox account connected to your OptiSigns account is listed in **Settings** → **Integrations** → **Dropbox**. From there you can:

- **Shared** - Turn sharing with your team on or off. When you stop sharing an account, apps that already use it keep working, but teammates can no longer choose it for new apps.
- **Edit** - Reconnect the account, for example after its Dropbox password changed.
- See which Dropbox apps use the account, and remove an account you no longer need.

![Integrations page Dropbox connections list with the Shared switch highlighted on the top row](https://support.optisigns.com/hc/article_attachments/58095961891731)

To switch an existing Dropbox app to another account, open the app and click its **Dropbox account**. OptiSigns asks **Change Dropbox account?** The app keeps the same folder and syncs it with the new account, so pick an account that can open this folder, or the files will stop syncing. Click **Change account** to continue.

![Change Dropbox account confirmation with the Change account button highlighted](https://support.optisigns.com/hc/article_attachments/58095975835539)

---

## Supported Files and Limitations

The Dropbox app syncs these file types, as long as their type is turned on under **File types**:

- **Images** - Including **JPG**, **PNG**, **GIF**, **BMP**, **SVG**, **TIFF** and **WEBP**
- **Videos** - Including **MP4**, **MOV**, **M4V**, **MKV**, **WEBM** and **AVI**. **WMV** isn't supported. For the best compatibility, we recommend MP4 videos encoded in **H.264**. If a video won't play, see [How to re-encode video files](https://support.optisigns.com/hc/en-us/articles/360038992973-Video-Codec-or-Video-Playback-Issues-and-How-to-Re-encode-Videos).
- **Documents** - **PDF**, **PowerPoint** (PPT, PPTX), **Word** (DOC, DOCX, ODT) and **Excel** (XLS, XLSX, ODS)

Some limits to keep in mind:

- Sub-folders aren't supported. Only files directly inside the folder you choose are synced.
- Files over **100 MB** are skipped. For large videos, we recommend uploading them directly to OptiSigns.
- Up to **200** files per folder are synced. If a folder holds more, the 200 oldest are kept. For more than 200 files, split them across several folders.

### Troubleshooting

Here are a few of the more common issues our customers may face when using the Dropbox app, and how to solve them.

#### "This Dropbox Connection Stopped Working"

Dropbox no longer accepts the connection, usually because the password changed or access was revoked in Dropbox. A team admin can reconnect it in **Settings** → **Integrations** → **Dropbox** by clicking **Edit** on the account.

#### "This Dropbox Account No Longer Has Access to This Folder"

The folder was moved, deleted or unshared in Dropbox, so its files no longer sync. Restore access to the folder in Dropbox, or create a new Dropbox app for a folder the account can open.

#### "Add This Shared Folder to Your Dropbox to Use It"

The folder was shared with you but hasn't been added to your Dropbox yet. Add it to your Dropbox from the Dropbox website, then choose it again in **Select a folder**.

#### The Dropbox Account Was Turned Off or Removed

If a team admin turned off sharing or removed the account an app used, the app shows a notice explaining what happened. Pick another account from the **Dropbox account** list, or ask your admin to share or reconnect it.

#### A File Isn't Showing

Check that its type is on under **File types**, that it's directly inside the folder and not in a sub-folder, and that it's 100 MB or smaller. If **Always play new files** is off, show the file in the asset's file list. Then click **Refresh Data** to sync right away.

---

## Contact Support

Visit the [OptiSigns Help Center](https://support.optisigns.com/hc/en-us) or contact [support@optisigns.com](mailto:support@optisigns.com) for additional help with the Dropbox app.

---

## Related Articles

- [How to tell which Dropbox account that I linked to OptiSigns?](https://support.optisigns.com/hc/en-us/articles/360019588654)
- [How to Use the OneDrive App](https://support.optisigns.com/hc/en-us/articles/360050665253)
- [How to Use the Google Drive App](https://support.optisigns.com/hc/en-us/articles/360049518313)
- [How to Use the Local Folder App in OptiSigns](https://support.optisigns.com/hc/en-us/articles/1500001985341)
