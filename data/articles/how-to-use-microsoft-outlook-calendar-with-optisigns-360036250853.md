---
title: "How to Use Microsoft Outlook Calendar with OptiSigns"
slug: "how-to-use-microsoft-outlook-calendar-with-optisigns-360036250853"
article_id: "360036250853"
source_url: "https://support.optisigns.com/hc/en-us/articles/360036250853-How-to-Use-Microsoft-Outlook-Calendar-with-OptiSigns"
updated_at: "2026-11-25T18:09:29Z"
---

# How to Use Microsoft Outlook Calendar with OptiSigns

Article URL: https://support.optisigns.com/hc/en-us/articles/360036250853-How-to-Use-Microsoft-Outlook-Calendar-with-OptiSigns

Last updated: 2026-11-25T18:09:29Z

- [What You'll Need](#WhatYouNeed)
- [Creating a Microsoft Outlook Calendar App](#Creating)
- [Deploying a Microsoft Outlook Calendar App](#Deploying)
- [Frequently Asked Questions](#FAQs)

This article will show you how to display Microsoft's Calendar on your screens with OptiSigns.
The app works with both Office 365 Calendar and Outlook.com Calendar.

![Outlook Calendar app preview showing a week view with sample events, weather, and a clock](https://support.optisigns.com/hc/article_attachments/55981279575315)

---

## What You'll Need

- An OptiSigns account - [**Standard Plan** or higher](https://www.optisigns.com/pricing)
- An [OptiSigns-enabled device](https://support.optisigns.com/hc/en-us/articles/360021855653-What-hardware-and-devices-are-supported)
- A screen, [set up and paired with OptiSigns](https://support.optisigns.com/hc/en-us/articles/18823504383891-OptiSigns-Getting-Started-Guide)

You may also need Administrator access on your Microsoft account. See our [Frequently Asked Questions](#FAQs) section for more on that.

Also, see our other article on [Setting Up an Outlook Calendar with Shared Permissions](https://support.optisigns.com/hc/en-us/articles/45619214182803-How-to-Set-Up-an-Outlook-Calendar-App-with-Shared-Permissions), if that is what you need.

---

## Creating a Microsoft Outlook Calendar App

To display Microsoft Outlook Calendar onscreen, you'll need to create an app within OptiSigns.

First, go to the [OptiSigns Portal](http://app.optisigns.com/). Go to **Files/Assets → Apps.**

![OptiSigns Files/Assets page with arrows pointing to the Files/Assets tab and the Apps button](https://support.optisigns.com/hc/article_attachments/55981279577875)

Select **Outlook Calendar**.

![Add App dialog searched for Outlook, with an arrow pointing to the Outlook Calendar app](https://support.optisigns.com/hc/article_attachments/55981268243475)

The below screen should appear:

![Outlook Calendar setup screen with the Login with Microsoft dropdown and the Work and Personal Account login options](https://support.optisigns.com/hc/article_attachments/55981279587347)

Here, you have a few options.

If you have used a Microsoft account on the OptiSigns platform, you can select it from the dropdown. If you have not, you'll need to hit **Login with Work Account**, enter your Microsoft account information, and grant OptiSigns the necessary permissions. If you're using a Personal Account, click **Login with Personal Account**.

Then, hit **Next** within OptiSigns.

The below screen will then appear (with nothing filled in), along with a Preview:

![Outlook Calendar form with Name, Calendars, Title, Display Mode, and Only Show Ongoing and Upcoming Events](https://support.optisigns.com/hc/article_attachments/55981279591955)

- **Name -** Name of your calendar that you wish to see it labeled as within the OptiSigns platform. This name is internal to you only and ***will not*** be displayed on your screens.
- **Calendars -**  The dropdown will show all the calendars that are within the account. These can be calendars you created or subscribed to.
- **Title -** Title of the calendar. This ***will*** be displayed onscreen.
- **Display Mode -** Select the view of the calendar
  - **Schedule -** Linear listing of every event in succession by time and date.
  - **Day -** Listing the current day's event activity.
  - **Week -** Listing the current week's event activity
  - **Month -** Listing the current month's event activity
- **Only Show Ongoing and Upcoming Events -** Will ignore events in the past.

You may also switch between **Landscape** and **Portrait** for your Preview, depending on the orientation of the display you wish to display the app on.

![Outlook Calendar preview in Portrait orientation](https://support.optisigns.com/hc/article_attachments/55981279592851)

#### Theme Settings

![Theme Settings with Hide Background Image, Background Image, Theme, Text Color, event color option, and Font Size](https://support.optisigns.com/hc/article_attachments/55981279594899)

Toggle this open or closed. These settings will be reflected in the Preview on the right.

- **Hide Background Image -** Removes the Background Image from the app.
- **Background Image -** Choose between the Default image, or a Custom Background image. If Custom is chosen, a new option will appear:

  ![Background Image set to Custom, showing the Choose Photo field and Choose button](https://support.optisigns.com/hc/article_attachments/55981279597459)
- **Choose Photo -** Select the photo you wish to use as a Background Image. This must be an existing asset within OptiSigns.
- **Theme -** Choose between Light and Dark theme for your displays.
- **Text Color -** Change the color of your calendar's text.
- **Use Your Calendar Event Color -** Check to keep the existing event colors from your calendar. Uncheck if you want to change them.

![Use Your Calendar Event Color unchecked, showing the Event Background Color and Event Text Color fields](https://support.optisigns.com/hc/article_attachments/55981268266515)

- **Event Background Color -** Appears when "Use Your Calendar Event Color" is unchecked. This lets you change the color of how the event appears.
- **Event Text Color -** Appears when "Use Your Calendar Event Color" is unchecked. This lets you change the color of how the text on the event appears.
- **Font Size -** Change the size of the font on your Microsoft Outlook Calendar app.

#### Advanced

![Advanced section with Time Range, Slot spacing, Show Location, Auto Scroll, Time Format, Weather, Timezone, Language](https://support.optisigns.com/hc/article_attachments/55981268270739)

- **Time Range** **-** Choose the range of time you want to display. By default, it is set to **Full Day**, and you can choose **8AM - 5PM**, **9AM - 5PM**, or **Custom**. This will let you fine-tune the times you wish to actually show your calendar.
- **Slot spacing -** Changes the spacing of the slots within the calendar.
- **Show Location -** Show the location of your calendar's event.
- **Auto Scroll -** By default, the calendar will focus the display of events on current local time or your set time zone time. This can be less helpful if you anticipate viewers to be able to see all event activities of your calendar.
  Set Auto Scroll to Enable to pan the schedule so all times are shown.
- **Time Format -** Change between 12 hour and 24 hour clocks.
- **Weather -** Entering location information allows weather information to be overlaid on your calendar.
- **Timezone -** Change the timezone of the calendar. This defaults to the used device's timezone, but can be specified here if needed.
- **Language -** Choose between a variety of language options for the display.

Once you've set up the app, it's ready to be deployed.

---

## Deploying a Microsoft Outlook Calendar App

You can deploy your new Microsoft Outlook Calendar app as an individual asset, or as part of a [Split Screen](https://support.optisigns.com/hc/en-us/articles/360026559573-How-to-Create-and-Use-the-Split-Screen-App).

To get your new Microsoft Outlook Calendar asset to a screen, go to the **Screens** tab, then click the screen you want to assign it to.

![Screens page with arrows pointing to the Screens tab and a screen's Edit button](https://support.optisigns.com/hc/article_attachments/55981279613715)

This brings up the **Edit Screen** tab:

![Edit Screen dialog with arrows pointing to the Content Type dropdown and the Change button for Selected Asset](https://support.optisigns.com/hc/article_attachments/55981268278291)

Here, select **Asset** under Content type, then hit **Change** next to Selected Asset (if needed).

Then, select your created Microsoft Outlook Calendar asset:

![Select Asset dialog with the Outlook Calendar asset highlighted](https://support.optisigns.com/hc/article_attachments/55981268281747)

Now hit **Save**. Your Microsoft Outlook Calendar asset will now display on screen.

|  |
| --- |
| **NOTE** |
| Be sure to push the app to the intended screen first to test it - the Preview sometimes looks odd. |

You can also deploy it as part of a split screen, allowing you to show other assets at the same time. See how in our [Split Screen app article.](https://support.optisigns.com/hc/en-us/articles/360026559573-How-to-Create-and-Use-the-Split-Screen-App) It can also be displayed in a Playlist or Schedule.

---

## Frequently Asked Questions

#### Why does using Outlook or Office 365 Calendar require giving OptiSigns Admin permission to use?

OptiSigns uses Microsoft APIs for integration. In order for our integrations to work, the integration has to be approved by an administrator. This is the same across all integrations using Microsoft APIs.

This administrator access is only needed for first time access. Once the OptiSigns app is approved for use, other users can use OptiSigns directly.

#### I can't find the calendar I want to display. Why not?

A limitation of the integration is that OptiSigns can only display what is tied to a given Microsoft account. This means that any calendars shared with that account or present in Microsoft Rooms cannot be displayed.

To fix this, you can change the calendar directory from Rooms to a personal one. First, find the calendar you wish to display, then hit the **3-dot icon**and navigate to **Remove**:

![Outlook on the web calendar list with a calendar's menu open and Remove highlighted](https://support.optisigns.com/hc/article_attachments/42117346771219)

Next, hit **Add Calendar**. Find the calendar from the directory you wish to display, then add it to **My Calendars:**

![Outlook on the web Add calendar dialog on Add from directory, adding a room calendar to My calendars](https://support.optisigns.com/hc/article_attachments/42117351512467)

Now, the appropriate calendar should display once it's been recreated in OptiSigns.

---

## Related Articles

- [How to Set Up an Outlook Calendar App with Shared Permissions](https://support.optisigns.com/hc/en-us/articles/45619214182803?ref=related)
- [How to approve OptiSigns as Enterprise App on Microsoft Azure (for Power BI, Calendar, etc. access)](https://support.optisigns.com/hc/en-us/articles/4403616315539?ref=related)
- [How to Use the Calendar Mix app](https://support.optisigns.com/hc/en-us/articles/4408052949139?ref=related)
- [How to use Google Calendar with OptiSigns](https://support.optisigns.com/hc/en-us/articles/360019517953?ref=related)
- [How to Use the Microsoft Meeting Room App](https://support.optisigns.com/hc/en-us/articles/4406214738707?ref=related)

---

### That's all!

If you have feedback on how to make the how-to guides better, please let us know at: [support@optisigns.com](mailto:support@optisigns.com)
