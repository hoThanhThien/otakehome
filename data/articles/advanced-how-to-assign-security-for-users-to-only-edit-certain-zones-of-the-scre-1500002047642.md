---
title: "Advanced: How to assign security for users to only edit certain zones of the screens"
slug: "advanced-how-to-assign-security-for-users-to-only-edit-certain-zones-of-the-scre-1500002047642"
article_id: "1500002047642"
source_url: "https://support.optisigns.com/hc/en-us/articles/1500002047642-Advanced-How-to-assign-security-for-users-to-only-edit-certain-zones-of-the-screens"
updated_at: "2026-11-25T18:00:11Z"
---

# Advanced: How to assign security for users to only edit certain zones of the screens

Article URL: https://support.optisigns.com/hc/en-us/articles/1500002047642-Advanced-How-to-assign-security-for-users-to-only-edit-certain-zones-of-the-screens

Last updated: 2026-11-25T18:00:11Z

This article will guide you through how to assign security for users to only edit certain zones of the screens.
Use Case: a Company with 2 departments, Department A and Department B, each will have a section/zone of the screen that they can update freely, but they cannot change the zone belong to other departments. Administrators can edit modify the whole screen.

![mceclip0.png](https://support.optisigns.com/hc/article_attachments/360102952113)

To do this we will need to:

1) You need to add the users to the Account Member. Please set them as a User. Here is a related [article](https://support.optisigns.com/hc/en-us/articles/360016990233-Multi-users-Invite-your-team-members-to-your-account).

![mceclip22.png](https://support.optisigns.com/hc/article_attachments/360102942833)

2) Create Files/Assets folders for Department A & Department B

![mceclip23.png](https://support.optisigns.com/hc/article_attachments/360100781194)

3) Create 2 playlists: Department A & Department B

![mceclip13.png](https://support.optisigns.com/hc/article_attachments/360102942173)

4) Create a SplitScreen & Assign playlist

![mceclip4.png](https://support.optisigns.com/hc/article_attachments/1500001932161)

5) Set up security for Screens, Files/Assets, Playlist folders

For the screen: You can edit the "Change Permission" in the folder. You can set **Admin Only**.

Put your screens in this folder so only Admins can edit & change assignment for the screens.

![mceclip5.png](https://support.optisigns.com/hc/article_attachments/1500001932181)

![mceclip21.png](https://support.optisigns.com/hc/article_attachments/360100781154)

For the Department A folder in Files/Assets: You can edit the "Change Permission" in the folder. You can set it to **DepartmentA User**.

![mceclip10.png](https://support.optisigns.com/hc/article_attachments/360102941973)

For the Department B folder in Files/Assets: You can edit the "Change Permission" in the folder. You can set it to **DepartmentB User**.

![mceclip11.png](https://support.optisigns.com/hc/article_attachments/1500001932301)

For the Department A Playlist folder in Playlist: You can edit the "Change Permission" in the folder. You can set it to **DepartmentA User**.

![mceclip14.png](https://support.optisigns.com/hc/article_attachments/1500001932661)

For the Department B Playlist folder in Playlist: You can edit the "Change Permission" in the folder. You can set it to **DepartmentB User**.

![mceclip19.png](https://support.optisigns.com/hc/article_attachments/1500001932781)

Now we have:
Admin can see:

- Administration folder in the Screen.
- Department A and Department B folder in the Files/Assets
- Department A and Department B folder in the Playlist

DepartmentA User can see the

- Department A folder in the Files/Assets
- Department A Playlist Folder in the Playlist

DepartmentB User can see the

- Department B folder in the Files/Assets
- Department B Playlist Folder in the Playlist

If you have any additional questions, concerns or any feedback about OptiSigns, feel free to reach out to our support team at [support@optisigns.com](mailto:support@optisigns.com)

---

## Related Articles

- [Advanced Security: Managing User Roles](https://support.optisigns.com/hc/en-us/articles/360046356113?ref=related)
- [User Management Example - Chain Restaurant or Retail Store with Multiple Locations](https://support.optisigns.com/hc/en-us/articles/43657735780627?ref=related)
- [How to use Approval Workflow feature](https://support.optisigns.com/hc/en-us/articles/360063693093?ref=related)
- [How to Create and Use the Split Screen App](https://support.optisigns.com/hc/en-us/articles/360026559573?ref=related)
- [Folder Level Permissions](https://support.optisigns.com/hc/en-us/articles/360044600474?ref=related)
