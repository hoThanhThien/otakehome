---
title: "How to Use the OneDrive App"
slug: "how-to-use-the-onedrive-app-360050665253"
article_id: "360050665253"
source_url: "https://support.optisigns.com/hc/en-us/articles/360050665253-How-to-Use-the-OneDrive-App"
updated_at: "2026-12-04T20:40:01Z"
---

# How to Use the OneDrive App

Article URL: https://support.optisigns.com/hc/en-us/articles/360050665253-How-to-Use-the-OneDrive-App

Last updated: 2026-12-04T20:40:01Z

### In this article, we'll show how to play the files in a OneDrive folder on your digital signs.

- [What You'll Need and How It Works](#WhatYoullNeed)
- [Creating a OneDrive App](#CreatingAOneDriveApp)
- [Playback, Scale and Advanced Settings](#PlaybackScaleAndAdvancedSettings)
- [Managing the Files in Your Folder](#ManagingTheFilesInYourFolder)
- [Supported Files and Limits](#SupportedFilesAndLimits)
- [Troubleshooting](#Troubleshooting)

With the OneDrive app, you can play the files in a OneDrive folder on your screens: images, videos, and documents such as PDFs, PowerPoint, Word and Excel files. The app keeps the folder in sync, so when you add, change or remove a file in OneDrive, your screens update too. Your team can change what's on screen without ever signing in to OptiSigns.

Let's get started.

---

## What You'll Need

- An OptiSigns account with a [**Standard Plan** or higher](https://www.optisigns.com/pricing)
- A Microsoft account (personal, work or school) that can open the OneDrive folder you want to show
- An [OptiSigns-enabled device](https://support.optisigns.com/hc/en-us/articles/360021855653)
- A screen, set up and paired with OptiSigns ([see our Getting Started guide](https://support.optisigns.com/hc/en-us/articles/18823504383891))

---

## How It Works

You connect a Microsoft account and pick one OneDrive folder. OptiSigns copies the folder's files and plays them one after another, like a playlist. Images and video clips play for the time you set, and documents play one page at a time.

When something changes in the folder, OneDrive tells OptiSigns and the change syncs automatically. A full sync also runs on a schedule you choose, to catch anything that was missed.

---

## Creating a OneDrive App

From the OptiSigns portal, go to **Files/Assets** and select **Apps**.

![Files/Assets page with the Apps button highlighted in the left sidebar](https://support.optisigns.com/hc/article_attachments/58096577477523)

Search for **OneDrive** and select the **OneDrive** app.

![Add App dialog searched for OneDrive, with the OneDrive app card highlighted](https://support.optisigns.com/hc/article_attachments/58096577478675)

The OneDrive app settings will open on **Account & folder**.

![OneDrive app form on Account & folder, with Microsoft account, Name and File types](https://support.optisigns.com/hc/article_attachments/58096567851667)

Under **Microsoft account**, sign in with the Microsoft account that can open your folder. You can use a personal account or a work or school account.

![Microsoft sign-in window asking for an email, phone or Skype name](https://support.optisigns.com/hc/article_attachments/360076676853)

Right after you sign in, choose who can use this Microsoft account:

- **Only me** - Only you can use the account in your assets. This is the default.
- **Share with team** - Your teammates can use the account to sync folders in their own assets.

OptiSigns remembers the account, so next time you can pick it from **Microsoft account** without signing in again. To use a different account, open the list and click **Add another Microsoft account**.

![Microsoft account list open, with Add another Microsoft account highlighted](https://support.optisigns.com/hc/article_attachments/58096567852307)

Next, choose the folder you want to show.

![OneDrive file picker showing My files, with an arrow on the demo folder](https://support.optisigns.com/hc/article_attachments/360076676873)

|  |
| --- |
| **IMPORTANT** |
| You can't change the folder after the asset is saved. To show a different folder, create a new OneDrive app. |

Then fill in the rest:

- **Name** - The name of your OneDrive asset. This is for organizational purposes within OptiSigns only and will not display on your screens.
- **File types** - Which kinds of files in the folder play on screen: **Images**, **Videos**, **PDF**, **PowerPoint**, **Word** and **Excel**. All six are on for a new asset. Remove any you don't want to play.

Set any **Playback**, **Scale Settings** and **Advanced** options you want (see below), then hit **Save**. You'll have created a OneDrive app, and it will appear in your **Files/Assets**. Depending on how many files are in your folder, the first sync may take a moment, as every file is copied to OptiSigns.

---

## Playback, Scale and Advanced Settings

Click **Playback** to choose what plays, in which order and for how long.

![Playback section with Always play new files, durations, Play order and transitions](https://support.optisigns.com/hc/article_attachments/58096567853843)

- **Always play new files** - On by default: new files in the folder start playing as soon as they sync. Turn it off to approve new files first. They then stay hidden until you show them (see **Managing the Files in Your Folder** below).
- **Duration for Image** - How long each image shows, in seconds. The default is 10.
- **Default duration per page** - How long each page of a document shows, in seconds. The default is 15, and the shortest is 3.
- **Max Video Duration** - The longest each video plays, in seconds. The default is 0, which plays every video to the end. For example, at 60, a 90-second video is cut off after 60 seconds, while a 45-second video plays in full.
- **Play order** - **Name (A–Z)**, **Name (Z–A)**, **Newest first**, **Oldest first** or **Random**.
- **Transition Effects** - The effect between each file: **None**, **Fade**, **Slide from Right**, **Slide from Left**, **Rotate In**, **Flip** or **Gallery**.
- **Transition Speed** - How fast the transition plays, from slow to fast.

|  |
| --- |
| **TIP** |
| To control the order by name, rename your files in OneDrive, for example by starting each name with 1, 2, 3, and leave **Play order** on **Name (A–Z)**. |

![OneDrive folder listing three image files renamed with 1, 2 and 3 prefixes](https://support.optisigns.com/hc/article_attachments/360076676913)

Click **Scale Settings** to choose how images, videos and documents fit your screen.

![Scale Settings with Scale Image, Scale Video and Scale Document all set to Fit](https://support.optisigns.com/hc/article_attachments/58096577482387)

**Scale Image**, **Scale Video** and **Scale Document** each offer:

- **Fit** - Keeps the original shape, with no distortion. This is the default.
- **Stretch** - Fills the screen, and can distort the file.
- **Zoom** - Fills the screen, and crops the edges.
- **None** - Shows the file at its original size.

Click **Advanced** for one more option:

![Advanced section with Force Sync Interval set to 12 hours](https://support.optisigns.com/hc/article_attachments/58096577483155)

- **Force Sync Interval** - How often, in hours, OptiSigns runs a full sync of your folder. Changes are normally picked up automatically, and this scheduled sync catches anything that was missed. The default is 12, and you can set any value from 1 to 24.

---

## Managing the Files in Your Folder

To see what your asset will play, open it from **Files/Assets**. You'll see every file OptiSigns synced from the folder.

![An open OneDrive asset showing its synced files, with Preview, Edit Settings and Close](https://support.optisigns.com/hc/article_attachments/58096577484947)

Click **Preview** to see the files in the order they'll play.

To keep a file off your screens without deleting it from OneDrive, hover over it and click the eye icon (**Hide file**). Click it again (**Show file**) to put the file back. If you turned off **Always play new files**, this is also how you approve a new file: it arrives hidden, and you show it when it's ready.

![A synced file card with the Hide file eye icon in its top-right corner](https://support.optisigns.com/hc/article_attachments/58096567863443)

To find files quickly, use the filter at the top to show **All** files, only the ones **Playing**, or only the **Hidden** ones.

To change the asset's settings, click **Edit Settings**. To sync right away, click **Refresh Data** next to the folder.

![OneDrive settings for a saved asset, with an arrow on Refresh Data next to the folder](https://support.optisigns.com/hc/article_attachments/58096577488915)

---

## Managing Your Microsoft Accounts

Team admins can see and manage every saved Microsoft account in one place. Go to **Integrations** under your main menu and click the **OneDrive** tab.

![Integrations page on the OneDrive tab, with an arrow on Add Connection](https://support.optisigns.com/hc/article_attachments/58096577491219)

From there, admins can:

- Add an account with **Add Connection**.
- See each account's status, and turn sharing with the team on or off with the **Shared** switch.
- **Edit** an account to reconnect it.
- Click **⋮** next to an account to **Revoke** it, see **Where Used**, or **Delete** it. Assets that use a revoked or deleted account keep playing their last synced files but stop syncing.

---

## Deploying a OneDrive App

To show your folder on a screen, go to the **Screens** tab and click **Edit** next to the screen. Select **Asset** under **Content Type**, then click **Change** next to **Selected Asset**.

![Edit Screen dialog with Content Type set to Asset and an arrow on Change](https://support.optisigns.com/hc/article_attachments/58096577495187)

Pick your OneDrive asset and click **Select**. Then hit **Save**.

![Select Asset dialog searched for OneDrive, with the OneDrive asset highlighted](https://support.optisigns.com/hc/article_attachments/58096567868563)

Your OneDrive app can also play in a Playlist or Schedule, or as one zone of a [Split Screen](https://support.optisigns.com/hc/en-us/articles/360026559573).

---

## Supported Files and Limits

The OneDrive app syncs these files from your folder, as long as their type is on under **File types**:

- **Images** - JPG, PNG, GIF, BMP and WebP files.
- **Videos** - MP4, MOV, M4V, WebM, AVI, MKV and WMV files. For the best compatibility, we recommend MP4 videos encoded in H.264. If a video won't play, see [How to re-encode video files](https://support.optisigns.com/hc/en-us/articles/360038992973-Video-Codec-or-Video-Playback-Issues-and-How-to-Re-encode-Videos).
- **PDF** - PDF files.
- **PowerPoint** - PPT and PPTX files.
- **Word** - DOC, DOCX and ODT files.
- **Excel** - XLS, XLSX and ODS files.

PDF, PowerPoint, Word and Excel files play one page at a time. Any other files in the folder, such as CSV or TXT files, are skipped. For the full list of file types OptiSigns supports on its own, see [What types of files are supported?](https://support.optisigns.com/hc/en-us/articles/360016342373)

Keep these limits in mind:

- Only files directly inside the folder you chose are synced. Files in sub-folders are skipped.
- Each file must be 100 MB or smaller. Larger files are skipped. For large videos, we recommend uploading them directly to OptiSigns.
- Up to 200 files per folder are synced. If a folder has more, the 200 oldest files are synced. For more than 200 files, split them across several folders.

---

## Troubleshooting

Here are a few of the more common issues our customers may face when using the OneDrive app, and how to solve them.

#### My Folder Stopped Syncing, and the Asset Says "Connection Stopped Working"

The Microsoft account behind the asset can no longer connect. This happens when someone changes the account's password, a sign-in now needs multi-factor authentication, or a Microsoft 365 admin blocks access. Your screens keep playing the last synced files in the meantime.

Click **Edit Settings** and choose another account under **Microsoft account**. Or ask a team admin to reconnect the account from **Integrations** > **OneDrive**.

#### The Asset Says "No Folder Access"

The Microsoft account can no longer open this folder. The folder may have been unshared from that account, moved or deleted. In OneDrive, share the folder with the account again. Or click **Edit Settings**, choose another account that has access, and hit **Save**. The asset keeps the same folder.

#### The Asset Says "Account Revoked" or "Account Removed"

A team admin turned off or deleted the Microsoft account this asset used. Click **Edit Settings** and choose another account to resume syncing, or ask a team admin to turn the account back on from **Integrations** > **OneDrive**.

#### Microsoft Signs Me In With the Wrong Account

Microsoft signs you in with the account your browser is already using. To add a different Microsoft account, sign out of Microsoft in your browser first, or use a different browser or a new Chrome profile.

![Chrome profile menu with the Add Chrome profile option pointed out](https://support.optisigns.com/hc/article_attachments/46697859996051)

#### A File in My Folder Isn't Playing

Check these, in order:

- The file may be hidden. Open the asset and filter by **Hidden**. If it's there, click the eye icon to show it. If **Always play new files** is off, every new file arrives hidden.
- Its type may be off. Click **Edit Settings** and check **File types**.
- It may not be supported. Files in sub-folders, files over 100 MB and unsupported file types are skipped.
- The folder may have more than 200 files. Only the 200 oldest are synced.

#### A New or Changed File Hasn't Shown Up Yet

To sync right away, open the asset, click **Edit Settings**, then click **Refresh Data**. A full sync also runs at every **Force Sync Interval**.

#### My Screen Shows Old Files While It's Offline

If a screen loses its internet connection, it keeps playing the files it already has. It catches up once it's back online.

---

## Contact Support

Visit the [OptiSigns Help Center](https://support.optisigns.com/hc/en-us) or contact [support@optisigns.com](mailto:support@optisigns.com) for additional help with the OneDrive app.

---

## Related Articles

- [How to Use Microsoft Excel Online with OptiSigns](https://support.optisigns.com/hc/en-us/articles/4529298306963)
- [How to Use Microsoft PowerPoint with OptiSigns](https://support.optisigns.com/hc/en-us/articles/4414355658899)
- [How to Use the Google Drive App](https://support.optisigns.com/hc/en-us/articles/360049518313)
- [How to Use the Dropbox App](https://support.optisigns.com/hc/en-us/articles/360050665413)
- [Displaying SharePoint Sites on OptiSigns](https://support.optisigns.com/hc/en-us/articles/4414539282067)
