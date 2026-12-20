---
title: "How to Use RTSP Streams on OptiSigns Devices"
slug: "how-to-use-rtsp-streams-on-optisigns-devices-8098889840531"
article_id: "8098889840531"
source_url: "https://support.optisigns.com/hc/en-us/articles/8098889840531-How-to-Use-RTSP-Streams-on-OptiSigns-Devices"
updated_at: "2026-12-09T17:44:19Z"
---

# How to Use RTSP Streams on OptiSigns Devices

Article URL: https://support.optisigns.com/hc/en-us/articles/8098889840531-How-to-Use-RTSP-Streams-on-OptiSigns-Devices

Last updated: 2026-12-09T17:44:19Z

### In this article, we'll show you how to play a live RTSP camera stream on your screens.

- [What You'll Need and Which Devices Play RTSP](#WhatYoullNeed)
- [Add the RTSP Stream App](#AddTheRTSPStreamApp)
- [Play RTSP Through VLC](#PlayRTSPThroughVLC)
- [Troubleshooting](#Troubleshooting)

The RTSP Stream app shows a live feed from an IP camera on your screens. Once you've added it, you can assign it to as many screens as you like, or add it to a Playlist or Schedule.

---

## What You'll Need

- The RTSP URL of your camera or stream. The format depends on your camera; check its manual.
- An OptiSigns screen on the same network as the camera.
- For Windows and Mac screens: a computer on the same network that can run [VLC Media Player](https://www.videolan.org/vlc/index.html).

---

## Which Devices Play RTSP Directly

Some players open the RTSP stream themselves. Others need it converted to an HTTP stream with VLC Media Player first.

- **Android and Fire TV devices** - Play RTSP streams directly.
- **OptiSigns Pro Player and ProMax** - Play RTSP streams directly.
- **Linux and Raspberry Pi** - Play RTSP streams directly when the mpv player is installed (on Raspberry Pi, omxplayer works too). Without it, use VLC as described in [Play RTSP Through VLC](#PlayRTSPThroughVLC).
- **Windows and Mac** - Can't play RTSP streams directly. Use VLC as described in [Play RTSP Through VLC](#PlayRTSPThroughVLC).

To install mpv on Ubuntu, Debian or Raspberry Pi OS, run `sudo apt install mpv` in a terminal, then restart the OptiSigns app so it finds mpv.

|  |
| --- |
| **NOTE** |
| The notice in the RTSP Stream settings lists Android and Fire TV only. The devices above that play RTSP directly do so without any extra setup in the app. |

---

## Add the RTSP Stream App

Sign in to [app.optisigns.com](https://app.optisigns.com), go to **Files/Assets** and click **Apps**. Search for **RTSP Stream** and click it.

![Add App dialog with RTSP Stream typed in the search box and the RTSP Stream app card highlighted](https://support.optisigns.com/hc/article_attachments/58422415559827)

Fill in the RTSP Stream settings:

- **Name** - The name you'll see in your asset list. It is not shown on your screens.
- **URL** - The RTSP URL of your stream, for example `rtsp://username:password@192.168.1.20:554/stream1`.

![RTSP Stream settings with the Name and URL fields, the supported devices notice and the Save button](https://support.optisigns.com/hc/article_attachments/58422420407187)

Click **Save**. Your RTSP Stream is now an asset. Assign it to a screen, or add it to a Playlist or Schedule. To change it later, click it in **Files/Assets**.

|  |
| --- |
| **NOTE** |
| The camera must be on the same network as your screen, and the screen must be able to reach the address in the URL. |

---

## Play RTSP Through VLC

![RTSP Stream app icon plus the OptiSigns icon, with Windows and Raspberry Pi logos](https://support.optisigns.com/hc/article_attachments/58422420411923)

Use this method for Windows and Mac screens, and for Linux or Raspberry Pi screens without mpv. VLC Media Player on a computer on your network converts the RTSP stream to an HTTP stream, and OptiSigns plays that.

|  |
| --- |
| **IMPORTANT** |
| Keep VLC running on that computer. If VLC closes, the stream stops on your screens. |

### Convert the Stream in VLC

Open VLC Media Player, go to **Media** and click **Open Network Stream**.

![VLC Media menu with Open Network Stream highlighted](https://support.optisigns.com/hc/article_attachments/58422420413971)

On the **Network** tab, type your RTSP URL in **Please enter a network URL**.

![VLC Open Media dialog on the Network tab with an RTSP URL entered](https://support.optisigns.com/hc/article_attachments/58422415570963)

Click the arrow next to **Play** and select **Stream**.

![VLC Open Media dialog with the Play dropdown open and Stream highlighted](https://support.optisigns.com/hc/article_attachments/58422420421139)

Click **Next**.

![VLC Stream Output source step showing the RTSP URL with an arrow on Next](https://support.optisigns.com/hc/article_attachments/58422420424851)

In **New destination**, select **HTTP** and click **Add**.

![VLC Stream Output destination step with HTTP selected in the New destination list](https://support.optisigns.com/hc/article_attachments/58422415582867)

Type **9999** in **Port** and **/stream.ogv** in **Path**, then click **Next**. Your stream will be available at `http://<the computer's IP address>:9999/stream.ogv`.

![VLC HTTP destination with port 9999 and path /stream.ogv entered](https://support.optisigns.com/hc/article_attachments/58422415584915)

Under **Profile**, select **Video - Theora + Vorbis (OGG)** and click **Next**.

![VLC transcoding options with the Video - Theora + Vorbis (OGG) profile selected](https://support.optisigns.com/hc/article_attachments/58422415589779)

Check **Generated stream output string**: it must contain **vcodec=theo** and **mux=ogg**. Change it by hand if it doesn't. Then click **Stream**.

![VLC option setup showing the generated stream output string and the Stream button](https://support.optisigns.com/hc/article_attachments/58422415592595)

VLC starts converting. The progress bar moves while it streams.

![VLC converting the RTSP stream with the progress bar running](https://support.optisigns.com/hc/article_attachments/58422420438931)

### Add the Stream to OptiSigns

Add the RTSP Stream app as described in [Add the RTSP Stream App](#AddTheRTSPStreamApp). In **URL**, enter the HTTP address from VLC, `http://<the computer's IP address>:9999/stream.ogv`, instead of the RTSP URL.

![RTSP Stream settings with Mondo Cool as the name and an HTTP stream URL entered](https://support.optisigns.com/hc/article_attachments/58422420443539)

Click **Save**, then assign the RTSP Stream to your screen.

---

## Troubleshooting

Here are a few of the more common issues our customers may face when using the RTSP Stream app, and how to solve them.

#### The Stream Stays Black on a Screen That Plays RTSP Directly

Check that the RTSP URL plays in VLC on a computer on the same network. If it doesn't play there, the URL, the username and password, or the camera's network settings are wrong.

#### The Stream Doesn't Play on a Linux or Raspberry Pi Screen

Check that mpv is installed (or omxplayer on Raspberry Pi), and restart the OptiSigns app after installing it. If you'd rather not install mpv, use [Play RTSP Through VLC](#PlayRTSPThroughVLC).

#### The Stream Doesn't Play on a Windows or Mac Screen

These screens can't open an RTSP URL. Check that the URL in the app is the HTTP address from VLC, not the RTSP URL, and that VLC is still running and streaming on the computer.

#### The Stream Plays in VLC but Not on the Screen

Check that the screen is on the same network as the computer running VLC, and that no firewall on that computer blocks port 9999.

---

## Contact Support

Visit the [OptiSigns Help Center](https://support.optisigns.com/hc/en-us) or contact [support@optisigns.com](mailto:support@optisigns.com) for additional help with RTSP streams.

---

## Related Articles

- [How to use the Video Stream app](https://support.optisigns.com/hc/en-us/articles/8369526604435?ref=related)
- [How to use HDMI & other video input sources in with OptiSigns](https://support.optisigns.com/hc/en-us/articles/1500002042241?ref=related)
- [How to put Live TV on your screens with OptiSigns](https://support.optisigns.com/hc/en-us/articles/10159088954387?ref=related)
- [Video Codec or Video Playback Issues and How to Re-encode Videos](https://support.optisigns.com/hc/en-us/articles/360038992973?ref=related)
