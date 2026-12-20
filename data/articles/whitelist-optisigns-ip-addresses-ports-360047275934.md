---
title: "Whitelist OptiSigns IP Addresses & Ports"
slug: "whitelist-optisigns-ip-addresses-ports-360047275934"
article_id: "360047275934"
source_url: "https://support.optisigns.com/hc/en-us/articles/360047275934-Whitelist-OptiSigns-IP-Addresses-Ports"
updated_at: "2026-12-15T15:58:53Z"
---

# Whitelist OptiSigns IP Addresses & Ports

Article URL: https://support.optisigns.com/hc/en-us/articles/360047275934-Whitelist-OptiSigns-IP-Addresses-Ports

Last updated: 2026-12-15T15:58:53Z

### In this article, you'll find every address, IP and port your firewall needs to allow for OptiSigns.

- [What You'll Need and How It Works](#WhatYoullNeed)
- [Option 1: Allow by Domain (Recommended)](#Option1AllowByDomainRecommended)
- [Option 2: Allow Exact Domains](#Option2AllowExactDomains)
- [Option 3: Allow by IP Address](#Option3AllowByIPAddress)
- [Features and Third-Party Services](#Features)
- [Troubleshooting and Frequently Asked Questions](#TroubleshootingAndFAQ)

If your network restricts outgoing traffic, allow the addresses below so your screens can download content and your team can use the OptiSigns portal. Each list is one address per line, so you can copy it and paste it straight into your firewall.

---

## What You'll Need

- Access to your firewall, proxy or web filter settings, or someone on your IT team who can change them.
- A list of the OptiSigns features and player types you use, so you add only the lists you need.

---

## How It Works

Your screens and the portal only make outgoing connections to OptiSigns. Allow outgoing traffic on this port:

```auto
443/TCP (HTTPS and secure WebSocket)
```

OptiSigns doesn't need any incoming ports opened on your network.

|  |
| --- |
| **NOTE** |
| Screens keep a live secure WebSocket connection open to OptiSigns, so they update as soon as you change content. If your firewall inspects or cuts off long-lived HTTPS connections, exclude the OptiSigns addresses from that inspection. |

Pick one of the three options below, depending on what your firewall supports. Then add the lists under **Features** and **Third-Party Services** for anything you use.

---

## Option 1: Allow by Domain (Recommended)

If your firewall supports wildcard domains, this short list covers OptiSigns screens and the portal:

```auto
*.optisigns.com
*.optisignsapp.com
*.optisigns-cdn.com
signagecloud-prd.nyc3.cdn.digitaloceanspaces.com
optisigns-download.nyc3.digitaloceanspaces.com
identitytoolkit.googleapis.com
securetoken.googleapis.com
```

---

## Option 2: Allow Exact Domains

If your firewall doesn't support wildcards, allow every address in this list. It covers all screens and the portal:

```auto
api.optisignsapp.com
api.optisigns.com
api-prod-2.optisigns.com
api-prod-3.optisigns.com
api-prod-4.optisigns.com
api-prod-5.optisigns.com
ws-prod-1.optisigns.com
ws-prod-2.optisigns.com
ws-prod-3.optisigns.com
smallapp.optisigns.com
smallapp-api.prod.optisignsapp.com
analytic-api.optisignsapp.com
signagecloud-prd.nyc3.cdn.digitaloceanspaces.com
media.optisigns-cdn.com
cdn.optisigns.com
links.optisigns.com
app.optisigns.com
app1.optisigns.com
static.optisigns.com
prd-api-1.optisigns.com
prd-api-2.optisigns.com
auth.optisigns.com
identitytoolkit.googleapis.com
securetoken.googleapis.com
smallapp-request-apis.optisigns.com
canvas.optisigns.com
canvas-v3.optisigns.com
design.optisigns.com
social-player.optisigns.com
transforge-api.optisigns.com
```

Then add the update list for your player type, below.

### Player Updates

Add the list for each type of player you use, so it can download updates.

**Windows, Mac, Linux, Raspberry Pi, BrightSign and LG webOS Signage:**

```auto
optisigns-download.nyc3.digitaloceanspaces.com
download.optisignsapp.com
```

**OptiStick:**

```auto
download.optisignsapp.com
links.optisigns.com
```

**ProPlayer:**

```auto
software-update.optisigns.com
software-download.optisigns.com
download.optisigns-cdn.com
```

---

## Option 3: Allow by IP Address

If your firewall only works with IP addresses, allow this list. It covers the OptiSigns servers that use fixed IP addresses:

```auto
107.178.252.203
35.190.19.133
136.82.86.165
34.49.170.136
136.81.137.189
34.54.220.73
34.96.89.228
162.243.189.2
67.199.248.12
67.199.248.13
```

For ProPlayer updates, also add:

```auto
167.172.2.10
159.65.38.66
138.197.50.84
```

|  |
| --- |
| **IMPORTANT** |
| The portal (app.optisigns.com), your uploaded files and several apps are delivered through content delivery networks (Cloudflare and Amazon CloudFront), whose IP addresses change. An IP list can't cover them. Allow those by domain using Option 1 or 2, or allow Cloudflare's and Amazon CloudFront's published IP ranges. |

---

## Features

Add a list only if you use that feature.

**Device management (OptiStick and other managed devices):**

```auto
mdm-ws-prod-1.optisigns.com
mdm-ws-prod-2.optisigns.com
34.49.176.220
```

**YouTube:**

```auto
yt.optisigns.com
yt1.optisigns.com
```

**Sync Play:**

```auto
spss-ws.optisigns.com
```

**OptiSound background music:**

```auto
api.optisound.com
smallapp.optisound.com
35.244.240.186
```

**OptiSigns Engage:**

```auto
engage-admin.optisigns.com
```

**OptiSigns API and user provisioning (SCIM):**

```auto
graphql-gateway.optisigns.com
136.81.17.113
```

---

## Third-Party Services

OptiSigns uses these services for some features. Add the ones you use.

**File uploads (Transloadit):**

```auto
*.transloadit.com
s3.amazonaws.com
s3-eu-west-1.amazonaws.com
```

**Remote control (RealVNC):**

```auto
*.services.vnc.com
services.vnc.com
```

**Free images in the Designer (Unsplash):**

```auto
plus.unsplash.com
images.unsplash.com
```

**Branding portals (Cloudflare Pages):**

```auto
scio3-prod-branding.pages.dev
```

**Sports feeds (Sport Pulse):**

```auto
sportpulse.app
```

**Billing (Stripe):**

```auto
js.stripe.com
```

**AeriCast:**

```auto
screenshare.aericast.com
present.aericast.com
apps-api-prd.aericast.com
```

|  |
| --- |
| **NOTE** |
| Apps that show content from social media and other online services, such as Facebook, Instagram, YouTube and Google Calendar, connect to those services directly. They don't publish a fixed set of addresses, so if you restrict HTTPS by IP address, those apps may not work. |

---

## Troubleshooting and FAQ

Here are a few of the more common issues our customers may face when allowing OptiSigns through a firewall, and how to solve them.

#### My Screen Is Online but Shows a Black Screen

OptiSigns uses a content delivery network (CDN) to get files to your screens quickly. Some firewalls block CDNs. If your screen shows as online but stays black after you assign content, it may not be able to download your files.

First, check that your firewall allows every address in Option 1 or Option 2. If it still doesn't work, contact us at support@optisigns.com and we can turn off the CDN for your account. This requires the Engage plan or above.

#### What Is Each Address For?

If your security team needs to know why each address is on the list:

- **api.optisignsapp.com, api.optisigns.com and api-prod-2 to api-prod-5 (107.178.252.203)** - The OptiSigns service your screens talk to.
- **ws-prod-1 to ws-prod-3 (35.190.19.133, 136.82.86.165)** - The live connection that pushes content changes to your screens.
- **smallapp.optisigns.com and smallapp-api.prod.optisignsapp.com (34.49.170.136)** - Apps and file downloads.
- **analytic-api.optisignsapp.com (34.49.170.136)** - Proof-of-play and screen analytics.
- **media.optisigns-cdn.com, signagecloud-prd.nyc3.cdn.digitaloceanspaces.com and cdn.optisigns.com** - Your uploaded files and shared player files.
- **links.optisigns.com (67.199.248.12, 67.199.248.13)** - Download, update and share links.
- **app.optisigns.com, app1.optisigns.com (34.54.220.73) and static.optisigns.com** - The OptiSigns portal.
- **prd-api-1 and prd-api-2 (136.81.137.189)** - The portal's services.
- **auth.optisigns.com, identitytoolkit.googleapis.com and securetoken.googleapis.com** - Logging in.
- **smallapp-request-apis, canvas, canvas-v3, design and social-player** - Data sources, the Designer, the AI Designer, social media apps and the audit log.
- **transforge-api.optisigns.com (34.96.89.228)** - File uploads.
- **optisigns-download.nyc3.digitaloceanspaces.com (162.243.189.2) and download.optisignsapp.com** - Player app updates.
- **software-update, software-download (167.172.2.10, 159.65.38.66, 138.197.50.84) and download.optisigns-cdn.com** - ProPlayer updates.

#### Can OptiSigns Reach Content That Sits Behind My Firewall?

Yes. Some apps can fetch your content from a fixed OptiSigns IP address, which helps when the content sits behind a firewall or an IP allow-list. When you turn on the **Static IP** option for that content in OptiSigns, we fetch it from one of these addresses. Allow all of them on the server that hosts your content:

```auto
34.86.106.137
34.186.56.144
35.245.240.237
136.70.141.166
```

These replace 178.128.134.248, which we no longer use. Please remove it from your allowlist.

These addresses are shared by all OptiSigns customers, so keep your login or API key turned on as well.

The static IP connects over HTTPS on port 443 only.

---

## Contact Support

Visit the [OptiSigns Help Center](https://support.optisigns.com/hc/en-us) or contact [support@optisigns.com](mailto:support@optisigns.com) for additional help with allowing OptiSigns through your firewall.

---

## Related Articles

- [Set Up, Add, or Unpair a Screen](https://support.optisigns.com/hc/en-us/articles/360016374813)
- [How to Upload & Manage Your Files/ Assets](https://support.optisigns.com/hc/en-us/articles/360016247974)
- [Using an Enterprise Network (802.1x) with OptiSigns](https://support.optisigns.com/hc/en-us/articles/44890229616403)
- [What happen if internet connection is lost?](https://support.optisigns.com/hc/en-us/articles/360016376793)
