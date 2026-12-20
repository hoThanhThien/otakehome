---
title: "How to Set an Asset to Go Live or Expire at a Specific Time"
slug: "how-to-set-an-asset-to-go-live-or-expire-at-a-specific-time-360042736794"
article_id: "360042736794"
source_url: "https://support.optisigns.com/hc/en-us/articles/360042736794-How-to-Set-an-Asset-to-Go-Live-or-Expire-at-a-Specific-Time"
updated_at: "2026-12-02T23:02:29Z"
---

# How to Set an Asset to Go Live or Expire at a Specific Time

Article URL: https://support.optisigns.com/hc/en-us/articles/360042736794-How-to-Set-an-Asset-to-Go-Live-or-Expire-at-a-Specific-Time

Last updated: 2026-12-02T23:02:29Z

### In this article, we'll show you how to make an asset start and stop playing on its own, at the times you choose.

- [What You'll Need and How It Works](#WhatYoullNeed)
- [Set an Asset to Live or Expire](#SetAnAssetToLiveOrExpire)
- [How Live and Expire Assets Appear](#HowLiveAndExpireAssetsAppear)
- [Playlist and Schedule Behavior](#PlaylistAndScheduleBehavior)

Live and Expire lets an asset start playing at a date and time you choose, stop playing at another, or play only during the times of a schedule.

---

## What You'll Need

- An OptiSigns account on the [**Standard** plan or above](https://www.optisigns.com/pricing).
- Permission to edit assets in the folder that holds them.

---

## How It Works

An asset with Live and Expire set plays only while it is live. Outside that window, your screens skip it and move on to the next item. This works the same whether you push the asset directly to a screen or add it to a playlist or schedule.

For example, if your holiday season runs from December 1 to December 25, you can upload your holiday assets today, set them to go live on December 1 and set them to expire on December 25. Nobody on your team has to remember to add or remove the content on those days.

---

## Set an Asset to Live or Expire

Go to **Files/Assets**, hover over the asset you want to set and click its three-dot menu. Choose **Set Asset to Live/Expire**.

![Asset card three-dot menu open with Set Asset to Live/Expire highlighted](https://support.optisigns.com/hc/article_attachments/58186801371539)

To set several assets at once, check the box on each asset, then click **Set Live/Expire** in the action bar at the bottom of the page.

![Files/Assets page with two asset cards ticked and the action bar below, Set Live/Expire highlighted](https://support.optisigns.com/hc/article_attachments/58186808443795)

|  |
| --- |
| **NOTE** |
| **Set Live/Expire** is not available when your selection includes a folder or an app that can't expire. Flash Message and CAP Alert assets have their own **Expire Now** option in the three-dot menu instead. |

Either way, the **Set Asset to Live / Expire** window opens. Pick how the asset should go live and expire with **Type**:

- **One time** - The asset goes live and expires once, at the times you set.
- **Schedule** - The asset is live only during the times of a schedule you choose, and can repeat.

### One Time Settings

![Set Asset to Live / Expire window with Type set to One time and Live At and Expire At chosen](https://support.optisigns.com/hc/article_attachments/58186808448403)

- **Live Time** - When the asset starts playing.
- **Live Immediately** - The asset is available right away and plays wherever it is already used.
- **Live At** - Pick the date and time the asset goes live.
- **Expire Time** - When the asset stops playing.
- **Non Expiring** - The asset keeps playing after it goes live, with no end date.
- **Expire At** - Pick the date and time the asset stops playing. To use it again later, set a new **Live At** time in the future.
- **Time Zone** - The time zone the live and expire times are measured in.
- **Automatically delete this asset after it expired** - Check this box to delete the asset from Files/Assets once it expires.

Click **Save** when you are done. The expire time must be after the live time, and you need at least one of the two.

### Schedule Settings

When **Type** is **Schedule**, choose a schedule from the **Schedule** list. Click **New** in the list to create a new one; a schedule editor opens where you set the days and times the asset should be live. Once a schedule is selected, the pencil button next to it opens the same editor so you can change it.

![Set Asset to Live / Expire window with Type set to Schedule and the schedule list open showing New](https://support.optisigns.com/hc/article_attachments/58186801378963)

Choose the **Time Zone**, then click **Save**.

While one of the schedule's time slots is active, the asset shows an **Expire in…** badge counting down to the end of that slot, and an **Expiring** label in playlists.

|  |
| --- |
| **NOTE** |
| If the schedule has no upcoming time slots, for example because you have not added any yet, the asset shows as **Expired** and counts in the playlist's expired-items banner. Add a future time slot to the schedule to fix it. |

### Reset Live and Expire Settings

To remove Live and Expire from an asset, open **Set Asset to Live/Expire** on it again and click **Reset**. The **Reset** button appears once the asset has settings saved, and always when you have several assets selected. Confirm with **Reset** in the window that follows.

![Reset Live / Expire Settings confirmation over the Set Asset(s) to Live / Expire window, Reset highlighted](https://support.optisigns.com/hc/article_attachments/58186808462739)

---

## How Live and Expire Assets Appear

Once saved, the asset's card in Files/Assets can show a status badge in the bottom-left corner of its thumbnail. Hover over the badge to see the exact date and time.

- **Live in…** - The asset has a **Live At** time that has not arrived yet, for example "Live in 2 days".
- **Expire in…** - The asset is live and expires within the next 7 days, for example "Expire in 3 days". An asset that expires more than 7 days from now shows no badge until it is 7 days away.
- **Live since…** - The asset is live and has no expire time.
- **Expired…** - The expire time has passed, for example "Expired 6 months ago". This badge stays until you change or reset the settings, or delete the asset.

|  |
| --- |
| **NOTE** |
| No badge does not mean the settings are missing. An asset that is live and expires more than 7 days from now shows no badge, but it still plays and expires at the times you set. To check an asset's settings, open **Set Asset to Live/Expire** on it. |

Every asset with Live and Expire settings also gets the **[Live & Expire]** tag, however far away its dates are. Click the tag in the Files/Assets sidebar to see all of these assets at once. The tag is removed when you reset the settings.

![Asset card in Files/Assets with an Expired status badge highlighted in its bottom-left corner](https://support.optisigns.com/hc/article_attachments/58186801382035)

You can add these assets to any playlist or schedule, just like any other asset. Inside a playlist, each of these items shows a short label instead: **Scheduled** before it goes live, **Expiring** in the last 7 days before it expires, and **Expired** after that. Hover over the label to see the exact date.

---

## Playlist and Schedule Behavior

When a playlist or schedule holds expired assets, a banner at the top of it shows how many, for example "3 expired items in this playlist". Items that have not gone live yet are not counted. The banner stays until the expired items are removed or their settings are changed. Click the banner to see the full list.

![Playlist with the "1 expired item in this playlist" banner highlighted above an Expired asset](https://support.optisigns.com/hc/article_attachments/58186808468371)

The list shows each expired item's title, its type and where it sits:

- **Playlists** - The date it expired and its position in the playlist.
- **Schedules** - The date of the event that uses it.

![Expired items in this playlist window listing the item title, type, expiry date and position](https://support.optisigns.com/hc/article_attachments/58186801387283)

Click the trash icon next to an item to remove it from the playlist or schedule and keep it tidy. To remove every expired item at once, click **Delete All**, then confirm with **Delete All** in the window that follows.

---

## Contact Support

Visit the [OptiSigns Help Center](https://support.optisigns.com/hc/en-us) or contact [support@optisigns.com](mailto:support@optisigns.com) for additional help with Live and Expire.

---

## Related Articles

- [Assign Default Content for Schedules](https://support.optisigns.com/hc/en-us/articles/360040943374)
- [Creating and Using Schedules with OptiSigns](https://support.optisigns.com/hc/en-us/articles/360016981853)
- [How To Create and Use Operational Schedules (HDMI-CEC, RS-232)](https://support.optisigns.com/hc/en-us/articles/28598173096723)
- [How to Control and Schedule Playlist Items](https://support.optisigns.com/hc/en-us/articles/20062273670163)
- [How to Create & Use Playlists](https://support.optisigns.com/hc/en-us/articles/28295104605843)
