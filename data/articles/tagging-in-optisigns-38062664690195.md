---
title: "Tagging in OptiSigns"
slug: "tagging-in-optisigns-38062664690195"
article_id: "38062664690195"
source_url: "https://support.optisigns.com/hc/en-us/articles/38062664690195-Tagging-in-OptiSigns"
updated_at: "2026-12-04T20:40:10Z"
---

# Tagging in OptiSigns

Article URL: https://support.optisigns.com/hc/en-us/articles/38062664690195-Tagging-in-OptiSigns

Last updated: 2026-12-04T20:40:10Z

### In this article, we will go over how to best use the tagging feature in OptiSigns to organize your assets and screens.

- [Screen Tagging](#ScreenTagging)
  - [Pushing to Multiple Screens](#Pushing)
  - [Tagging for Remote Commands](#RemoteCommands)
- [Asset Tagging](#AssetTagging)
  - [Single Asset Tagging](#SingleAsset)
  - [Multi Asset Tagging](#MultiAsset)
- [Tagging Use Examples](#UseExamples)
  - [Asset Tagging for Organization](#Organization)
  - [Screen Tagging for Simultaneous Updates](#SimultaneousUpdating)

Tagging is an essential tool for keeping your content and screens organized. They can be applied to any asset to allow for seamless sorting, and applied to screens to help identify screen location, screen type, hardware, and far more.

|  |
| --- |
| **NOTE** |
| Asset and screen tagging are distinct from [**content tags in playlists**](https://support.optisigns.com/hc/en-us/articles/20879903340947-How-to-Use-Content-Tags-in-The-Playlist). |

---

## Screen Tagging

Your screens can be tagged in much the same way as an asset. This has a number of different uses:

- Organizing numerous screens, by location, type of screen, etc.
- Grouping sets of screens together for quick pushes of assets or playlists
- Allowing Emergency Messages/CAP Alerts to appear on certain screens with specific tags
- Enabling Remote Commands to be able to alter the content displayed on multiple screens at once

You can add as many different tags as you want to a screen. Please note that these screen tags are separate from those tags you may have applied to your assets. For more information on tagging assets, see the [**Asset Tagging**](#AssetTagging) section later in this article.

To tag your screens, select the screens, then hit **Edit**.

![](https://support.optisigns.com/hc/article_attachments/38062664586387)

This will bring up the **Edit Group of Screens** tab.

![](https://support.optisigns.com/hc/article_attachments/38062664590355)

In the “Tags” section, you can click the field and you’ll be able to select from existing tags, or create a new one.

![](https://support.optisigns.com/hc/article_attachments/38062653681811)

### Pushing to Multiple Screens

The most commonly used feature of screen tagging is the ability to push content - be that an asset, playlist, or schedule - to multiple screens at once.

To do this, find the piece of content you wish to push, then click the **Three Dots**:

![](https://support.optisigns.com/hc/article_attachments/38062664596115)

This will open up the Options menu. Click **Push to Screens**. You’ll see the Push to Screens tab:

![](https://support.optisigns.com/hc/article_attachments/38062664602003)

Here, select the **Target** to say “Tags”:

![](https://support.optisigns.com/hc/article_attachments/38062664604691)

You can then select the Tags from your previously created Screen Tags.

![](https://support.optisigns.com/hc/article_attachments/38062653695891)

When done, hit **Push**. Your content will now display on any Online screens that have the tag you selected. This is a method OptiSigns uses to change what displays on numerous screens at once, and can be used to drastically speed up deployments.

### Tag Rules

With Tag Rules, it's possible to set a network of Tags for an Asset to display on.

For example, let's say you want an advertisement to play only in customer-facing screens, but only in certain locations. You can combine these screens into a single Tag Rule, then push content to only those screens.

To do this, select the **Target**to say **Tag Rules**on the Push to Screens tab:

![firefox_Cnp46Hnyhc.jpg](https://support.optisigns.com/hc/article_attachments/39406606002195)

Hit **New:**

**![firefox_GcChrnf831.jpg](https://support.optisigns.com/hc/article_attachments/39406610743827)**

This will bring up the Screen Tag Rule screen:

![rpA5cqMfxw.jpg](https://support.optisigns.com/hc/article_attachments/39406606004371)

Here, you have the ability to **Include**or **Exclude**certain tags using and/or logic commands. You can add **Rules**or **Rulesets**to make these as elaborate as you like:

![firefox_XiHCAOKT8K.jpg](https://support.optisigns.com/hc/article_attachments/39406606006547)

When you're ready to go, simply click on any Field and you'll be prompted to Add a tag via a dropdown menu:

![firefox_VwCzrxr0yH.jpg](https://support.optisigns.com/hc/article_attachments/39406606007699)

Now you're ready to include or exclude any tags you'd like. When you're finished, hit **Save**.

You'll then be able to select this Tag Rule on the Push to Screens tab, and use it across your assets.

### Tagging for Remote Commands

Screen tags can also be used by OptiSigns Remote Commands to send direct commands to multiple screens at a time. This can be anything from forcing an update to changing the content displaying on screen.

|  |
| --- |
| **NOTE** |
| Remote Commands can only be used by **Pro Plus** subscribers or above. |

For more information on how to send Remote Commands via tag, see our article on [**Remote Command Execution**](https://support.optisigns.com/hc/en-us/articles/360055486554-Remotely-Control-and-Command-OptiSigns-Devices).

---

## Asset Tagging

Tagging assets can be extremely helpful when you have many screens across many locations and when certain content does not apply to all screens.

For example, let’s say you want to advertise certain special deals in one location, but not another. This asset can be tagged with a simple “location” marker, which will signal where it should be displayed. You can apply as many tags as you like to a single asset.

Tags may only be applied to existing assets in OptiSigns. To learn how to create an asset, see our article on [**How to Upload and Manage Files and Assets**](https://support.optisigns.com/hc/en-us/articles/360016247974-How-to-Upload-Manage-Your-Files-Assets)**.**

Once there is an asset to tag, from within the **Files/Assets** tab on the OptiSigns portal, there are two methods to add/edit tags:

1. Single asset
2. Multiple (bulk) assets

### Single Asset Tagging

Single asset tagging is quite simple: just click the **Three Dots** on the asset you wish to tag, then choose **Edit Tags** from the drop down menu:

![](https://support.optisigns.com/hc/article_attachments/38062664617235)

This will open up the Edit Tags menu for this single asset:

![](https://support.optisigns.com/hc/article_attachments/38062653705235)

Clicking within the Tags field will bring up a list of existing tags that you can select from. You can also input a new tag here to create it.

![](https://support.optisigns.com/hc/article_attachments/38062664624019)

This feature is most useful for adding individual tags to specific assets that may be different from those around it.

### Multi Asset Tagging

The most useful way to apply tags to large numbers of assets at once is by multi tagging. This is similar to applying tags to a single asset, except it can be used to apply the tag(s) to numerous assets at once.

In order to do this, you’ll need to click the Circle icon in the upper left corner of the assets you want to tag.

![](https://support.optisigns.com/hc/article_attachments/38062664627603)

Once you’ve selected the assets you wish to apply the tag(s) to, click the “Edit Tags” button:

![](https://support.optisigns.com/hc/article_attachments/38062664630035)

This will open up the Edit Tags menu for this single asset:

![](https://support.optisigns.com/hc/article_attachments/38062653705235)

Clicking within the Tags field will bring up a list of existing tags that you can select from. You can also input a new tag here to create it.

![](https://support.optisigns.com/hc/article_attachments/38062664624019)

---

## Tagging Use Examples

OptiSigns tagging capabilities make it one of our most powerful features, with numerous capabilities being unlocked through it. Here, we’ll lay out some common use case examples. Bear in mind that there are numerous other ways to use tags to enhance your experience, and that these are but a few.

### Asset Tagging for Organization

Applying multiple tags to your assets will allow you to find them easier for when you need them. These tags can be anything from what type of material they are, to what the substance of the content is, to where they need to be displayed and far more.

Any time a tag is created, it is added to the list on the left of your screen in the **Files/Asset** tab:

![](https://support.optisigns.com/hc/article_attachments/38062653720851)

Any of these tags are clickable. Doing so will highlight them green.

![](https://support.optisigns.com/hc/article_attachments/38062653723283)

Now, this is useful on its own, as it will then only display assets which possess that tag:

![](https://support.optisigns.com/hc/article_attachments/38062653726227)

Selecting multiple tags will display any assets that have any of these tags:

![](https://support.optisigns.com/hc/article_attachments/38062664645651)![](https://support.optisigns.com/hc/article_attachments/38062653733139)

This can also be used inside any folder to the same effect:

![](https://support.optisigns.com/hc/article_attachments/38062653739539)

These tags, essentially, provide a filter for what content will be displayed. Combining these tags with your folders makes it extremely easy to locate assets relevant to what you’re looking for.

Tags can also be used to denote Expired assets (i.e. a Christmas message from last year), which makes them easy to filter out.

OptiSigns allows the creation of unlimited asset tags, but only 40 will display on the side menu.

### Screen Tagging for Simultaneous Updating

In this example, when creating a screen, we’ll add at least a couple of tags to it denoting the device’s primary location, device type, or device purpose:

![](https://support.optisigns.com/hc/article_attachments/38062653743507)

These “location” tags allow screens in a specific spot to receive commands quickly. The “device” type lets your IT team and our support team quickly identify the type of screen or device you’re running OptiSigns on in case of a problem. A “purpose” tag lets you identify which screens are being used for what purpose (ex. “Marketing” or “Internal”).

As we’ve mentioned before, setting these tags allows you to quickly push Assets, Playlists, or Schedules to screens, but there’s more to it. It also lets you batch update your hardware with the latest version of OptiSigns

Don’t forget: it’s possible to add as many tags as you’d like to any given screen or asset, so don’t hesitate to create complex webs or simple notation as you like. Feel free to experiment with the feature to make the easiest experience for your business.

---

## Related Articles

- [How to Use Content Tags in The Playlist](https://support.optisigns.com/hc/en-us/articles/20879903340947?ref=related)
- [Advanced Playlist Item Playback Control & Campaign Management](https://support.optisigns.com/hc/en-us/articles/22474034993043?ref=related)
- [Add 1 or multiple assets to many playlists at the same time](https://support.optisigns.com/hc/en-us/articles/4404616139411?ref=related)
- [Organizing your files, assets, playlists and schedules by using Folders](https://support.optisigns.com/hc/en-us/articles/360043670633?ref=related)

### That’s all!

OptiSigns is the leader in [digital signage software](https://www.optisigns.com/). If you have any additional questions, concerns or any feedback about OptiSigns, feel free to reach out to our support team at [support@optisigns.com](mailto:support@optisigns.com).
