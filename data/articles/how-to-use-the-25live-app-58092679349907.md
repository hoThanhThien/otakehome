---
title: "How to Use the 25Live App"
slug: "how-to-use-the-25live-app-58092679349907"
article_id: "58092679349907"
source_url: "https://support.optisigns.com/hc/en-us/articles/58092679349907-How-to-Use-the-25Live-App"
updated_at: "2026-12-09T18:21:27Z"
---

# How to Use the 25Live App

Article URL: https://support.optisigns.com/hc/en-us/articles/58092679349907-How-to-Use-the-25Live-App

Last updated: 2026-12-09T18:21:27Z

### In this article, we'll show how to display events from your 25Live calendar on your digital signs with OptiSigns.

- [What You'll Need, Plan Limits and How It Works](#WhatYoullNeed)
- [Creating a 25Live App](#CreatingA25LiveApp)
- [Choosing What Your Sign Shows](#ChoosingWhatYourSignShows)
- [Showing Your 25Live App on Screens](#ShowingYour25LiveAppOnScreens)
- [Troubleshooting](#Troubleshooting)

The 25Live app shows the published events from your CollegeNET 25Live calendar on your screens. Use it for a campus-wide list of what's happening today, the day's schedule for a single room, or a sign by a room's door that shows whether the room is in use right now. Your screens keep themselves up to date as events change in 25Live.

![25Live Agenda layout listing the events happening now and later today, with their times and rooms](https://support.optisigns.com/hc/article_attachments/58426098043411)

The app only reads your calendar. It never books rooms or changes anything in 25Live.

---

## What You'll Need

- An OptiSigns account on the [**Pro Plus Plan** or higher](https://www.optisigns.com/pricing)
- The link to a **published** 25Live Publisher calendar. Your 25Live administrator can give you this link. You don't need a 25Live username, password or API key.
- An [OptiSigns-enabled device](https://support.optisigns.com/hc/en-us/articles/360021855653)
- A screen, set up and paired with OptiSigns ([see our Getting Started guide](https://support.optisigns.com/hc/en-us/articles/18823504383891))

### Plan and App Limits

The 25Live app is available on the **Pro Plus Plan** and every higher plan. On a lower plan, clicking the 25Live app opens the **Change Plan** window so you can upgrade.

Each account can have up to **3** 25Live apps at a time. Every team in an account gets its own 3, and a sub-account counts as its own account. Moving a 25Live app to Trash frees up its spot.

|  |
| --- |
| **NOTE** |
| Need more than 3 25Live apps? Contact [support@optisigns.com](mailto:support@optisigns.com) and tell us how you plan to use them. Our Support team can raise the limit for your account. |

### How It Works

When you add your calendar link and click **Apply**, OptiSigns reads the calendar and fills the app's lists with its rooms, event types and organizations. You then choose a layout, narrow down which events appear, and save. From then on, the app checks your calendar for new and changed events on its own schedule, every 15 minutes by default.

|  |
| --- |
| **TIP** |
| To control exactly which events reach your signs, ask your 25Live administrator for a Publisher calendar made just for signage. |

---

## Creating a 25Live App

From the OptiSigns portal, go to **Files/Assets** and click **Apps**.

![OptiSigns Files/Assets page with the Apps button highlighted](https://support.optisigns.com/hc/article_attachments/58426098044435)

Search for **25Live** and click the **25Live** app.

![Add App dialog searched for 25Live, with the 25Live app card highlighted](https://support.optisigns.com/hc/article_attachments/58426098046739)

Type a **Name** for your app. The name helps you find the app in OptiSigns and isn't shown on your screens.

Paste your Publisher calendar link into **Calendar feed link** and click **Apply**. OptiSigns reads your calendar, fills in its rooms, event types and organizations, and sets the **Time zone** to match the calendar.

![25Live settings with a Name and calendar link entered and the Apply button highlighted](https://support.optisigns.com/hc/article_attachments/58426098047251)

|  |
| --- |
| **IMPORTANT** |
| Only 25Live Publisher links that start with **https://25livepub.collegenet.com/calendars/** can be read. Other calendar links, including **webcal://** links, don't work. |

Next, choose what your sign shows and which events appear, as described below.

---

## Choosing What Your Sign Shows

Open the **Layout** menu to choose what your sign shows.

![Layout menu open, listing Agenda, Event rooms, Room schedule and Room sign](https://support.optisigns.com/hc/article_attachments/58426098048019)

- **Agenda** - Events across many rooms. This is the default, shown at the top of this article.
- **Room schedule** - One room's events for the day, including what's on now and next.
- **Room sign** - One room, now and next. When nothing is booked, the sign shows the room as available.
- **Event rooms** - One event and every room it's using.

![Room schedule layout listing the day's events in one room](https://support.optisigns.com/hc/article_attachments/58426098051347)

![Room sign layout showing the room available until 5:00 PM, with what's on now, next and later today](https://support.optisigns.com/hc/article_attachments/58426098051731)

![Event rooms layout showing one event and the two rooms it's using](https://support.optisigns.com/hc/article_attachments/58426098051987)

Then fill in the rest of the main settings:

- **Design** - The look of the layout: **Timetable** (the default), **Campus panel**, **Day ruler**, **Photo board** or **Status field**. Your other settings stay the same when you switch. **Photo board** also needs a **Photo**.
- **Room on this sign** - The room the sign is for. Appears with the **Room schedule** and **Room sign** layouts.
- **Event** - The event to follow. Appears with the **Event rooms** layout and lists events that use two or more rooms in the next 30 days.
- **Title shown on screen** - The title at the top of your sign. Leave it empty to use the calendar's name from 25Live.

Your sign fits itself to landscape or portrait screens, so there's no orientation setting.

### Event Filters

Open **Event Filters** to choose which events appear. After you click **Apply**, every list is filled in from your calendar, so all published events show until you narrow them down.

- **Rooms** - Pick rooms, or type a word and press Enter to include every room whose name contains it, even rooms added later. **Agenda** layout only.
- **Event types** - Shows only events of the selected types. Every type except maintenance is selected at first.
- **Organizations** - Shows only events from the selected organizations. Every organization is selected at first.
- **Calendars** - Appears only when your link combines several calendars. Shows only events from the selected ones.
- **Hide events expecting fewer than** - Hides events with a smaller expected headcount, and events with no headcount in 25Live.
- **Only show events containing** - Shows only events whose title or organization has a word starting with one of these words.
- **Hide events containing** - Hides events whose title or organization has a word starting with one of these words.

![Event Filters section with the Event types list highlighted](https://support.optisigns.com/hc/article_attachments/58426098052115)

|  |
| --- |
| **NOTE** |
| On a **Room sign** or **Room schedule**, an event you've filtered out still shows as **Reserved**, so the room never looks free when it isn't. |

### Display Options

Open **Display Options** to control what each event shows and how much fits on your screen.

- **Show events for** - **Now and next**, **Today** (the default), **Today and tomorrow**, **Next 7 days** or **Custom**, up to 30 days ahead. **Agenda** layout only.
- **Hours to show** - Shows only events during these hours: **Full day** (the default), **7 AM to 11 PM**, **8 AM to 5 PM**, **9 AM to 5 PM** or **Custom**.
- **When there are more** - **Page through** shows one page of events at a time. **Scroll** moves the list slowly upward.
- **Event details to show** - The details listed with each event, such as **Time**, **Room**, **Organization** and **Event type**.
- **Hide past events** - Removes events once they've ended. On by default.
- **Starting soon alert** - Marks an event as starting soon, from **5 min before** to **60 min before**. The default is **15 min before**. Choose **Off** to turn it off.
- **Show free time** - Shows the free time between events. **Room schedule** layout only, on by default.
- **Overnight & multi-day events** - **Show on every day it spans** (the default) or **Show on start day only**.
- **Empty schedule message** - Your own text for when there are no events to show. Leave it empty for the default message.

![Display Options section with Show events for highlighted, set to Today](https://support.optisigns.com/hc/article_attachments/58426065885971)

### Theme Settings and Advanced

Open **Theme Settings** to set the look of your sign:

- **Theme** - **Light** (the default), **Dark** or **Custom**. Choose **Custom** to pick your own **Colors**.
- **Logo** - Your school's logo.
- **Font size** - How large the text is.
- **Show event titles in all caps** - Off by default.

Open **Advanced** for the remaining settings:

- **Time format** - **12-hour (2:30 PM)** (the default) or **24-hour (14:30)**.
- **Date format** - How dates are written.
- **Time zone** - Set from your calendar when you click **Apply**. Screens in another time zone still show campus time.
- **Language** - **English** (the default), **Español**, **Français**, **Deutsch** or **Svenska**.
- **Check for changes every** - How often the app reads your calendar: **10 minutes**, **15 minutes** (the default), **30 minutes** or **60 minutes**.

### Saving and Refreshing Your App

When your settings are ready, click **Save**. Your 25Live app is now in your **Files/Assets**.

Once the app is saved, its calendar link is locked. To show a different calendar, create a new 25Live app.

Your app checks for changes on its own. To pull in a change right away, double-click the app in **Files/Assets** and click **Refresh Data**. Your screens update within a minute or two.

![Saved 25Live app with its calendar link locked and the Refresh Data button highlighted](https://support.optisigns.com/hc/article_attachments/58426065886355)

---

## Showing Your 25Live App on Screens

Go to **Screens** and click **Edit** (the pencil icon) next to the screen that should show your events.

![Screens list with the Edit pencil icon highlighted on a screen](https://support.optisigns.com/hc/article_attachments/58426098057491)

In the **Edit Screen** window, set **Content Type** to **Asset**, then click **Change** next to **Selected Asset**.

![Edit Screen window with Content Type set to Asset and the Change button highlighted](https://support.optisigns.com/hc/article_attachments/58426065887635)

Search for your 25Live app, click it, and click **Select**. Then click **Save**. Your events now show on that screen.

![Select Asset window with the 25Live app selected](https://support.optisigns.com/hc/article_attachments/58426098059795)

You can also add your 25Live app to a [Playlist](https://support.optisigns.com/hc/en-us/articles/28295104605843) or a Schedule, or put it in one zone of a [Split Screen](https://support.optisigns.com/hc/en-us/articles/360026559573).

---

## Troubleshooting

Here are a few of the more common issues our customers may face when using the 25Live app, and how to solve them.

#### "Not supported in Free Plan" on My 25Live App

Your account is on a plan below Pro Plus, so your 25Live apps in **Files/Assets** carry this badge (it names your current plan, for example **Not supported in Free Plan** or **Not supported in Standard Plan**). You can't open, edit or duplicate them, or assign them to more screens, until you upgrade to the [**Pro Plus Plan** or higher](https://www.optisigns.com/pricing). 25Live signs that are already on your screens keep playing.

#### The Change Plan Window Opens When I Click the 25Live App

The 25Live app needs the Pro Plus Plan or higher. Choose Pro Plus or a higher plan to continue. On a sub-account, or if you can't manage billing, you'll see **Please contact your account admin to upgrade your plan.** instead. Ask your account admin to upgrade.

#### "Limit Reached" When Adding a 25Live App

The message reads **25Live is maxed out. To create more 25Live, please contact support@optisigns.com with more details on how you would be using 25Live in your organization.** Your account or team already has 3 25Live apps. Move one you no longer need to Trash, or contact [support@optisigns.com](mailto:support@optisigns.com) to have your limit raised.

#### "Paste a 25Live Publisher calendar link" or "Only 25Live Publisher calendar links can be read"

The link isn't a 25Live Publisher calendar link. Ask your 25Live administrator for the Publisher link. It starts with **https://25livepub.collegenet.com/calendars/**.

#### "The calendar did not answer in time" or "The calendar could not be reached"

25Live didn't respond. Wait a moment and click **Apply** again.

#### "Too many imports in a minute" or "The calendar is limiting requests"

Wait a minute, then click **Apply** or **Refresh Data** again.

#### "The calendar has no events in the next months"

The calendar has no upcoming published events. Ask your 25Live administrator to check that events are published to it.

#### "Click Apply to read the calendar, then Save"

You clicked **Save** before the calendar was read. Click **Apply** next to **Calendar feed link** first, then **Save**.

#### No Events Show on the Screen

There may be no published events in the time you chose, or your **Event Filters** may be hiding them. Widen **Show events for** or **Hours to show**, or loosen your filters.

#### A Room Is Missing From the List

A room appears only once it has a published event in 25Live. After that, open the saved app and click **Refresh Data**.

#### My Screen Isn't Showing the Latest Changes

The app checks your calendar as often as **Check for changes every** says. Click **Refresh Data** to update right away. If 25Live can't be reached, your screen keeps showing the last events it read.

25Live is a registered trademark of CollegeNET, Inc.

---

## Contact Support

Visit the [OptiSigns Help Center](https://support.optisigns.com/hc/en-us) or contact [support@optisigns.com](mailto:support@optisigns.com) for additional help with the 25Live app.

---

## Related Articles

- [How to Use the Calendar Mix app](https://support.optisigns.com/hc/en-us/articles/4408052949139?ref=related)
- [How to Use the Simple Calendar App](https://support.optisigns.com/hc/en-us/articles/360041481553?ref=related)
- [How to Create & Use Playlists](https://support.optisigns.com/hc/en-us/articles/28295104605843?ref=related)
- [How to Create and Use the Split Screen App](https://support.optisigns.com/hc/en-us/articles/360026559573?ref=related)
- [OptiSigns - Getting Started Guide](https://support.optisigns.com/hc/en-us/articles/18823504383891?ref=related)
