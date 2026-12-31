# 365 Dots: Google Play publishing kit

**Your daily walk, one dot at a time.**

Everything needed to publish 365 Dots (2027 edition) on Google Play. This is a private repository. Developer: **Chris Gold**.

| Detail | Value |
| --- | --- |
| App name | 365 Dots |
| Package name | `com.chrisgold.dots365` |
| Version name | `2027.1.0` |
| Version code | `1` |
| Platform | Native Android, Kotlin and Jetpack Compose |
| Android versions | Android 7.0 (API 24) and later; target SDK 37 |
| CPU architectures | arm64-v8a, x86_64 |
| Price | Free. No ads, no in-app purchases |
| Connectivity | 100% offline. No internet permission |
| Default language | English (United States), en-US |
| Builds | [GitHub Releases](https://github.com/AshThunder/365-dots-playstore/releases) |

The app shows a year grid of 365 dots in Months or Dots view, with a unique daily verse for every day of 2027 in KJV (default), NKJV or NIV. It includes monthly themes and special days, reading streaks and stats, favorites, daily notes and prayers, text and image sharing, three home screen widgets, a daily notification, a countdown, and light and dark themes.

## Before you start

- [ ] Add a contact email wherever this repository says **TODO: contact email**. A business Google Play account displays contact information publicly, so use an address you are comfortable showing.
- [ ] Host the privacy policy at a public URL and enter it here: **TODO: public privacy policy URL**. See the [hosting instructions](privacy-policy.md#publishing-this-policy-do-not-copy-this-section-to-the-public-page).
- [ ] Review the graphics in [assets](assets/README.md) and approve or replace the **app icon concept**.
- [ ] Keep this repository **private**.

## Files

| File | Purpose |
| --- | --- |
| [store-listing/en-US](store-listing/en-US/) | Title, short description, full description and release notes |
| [store-listing/category-and-tags.md](store-listing/category-and-tags.md) | Category and tags |
| [privacy-policy.md](privacy-policy.md) and [privacy-policy.html](privacy-policy.html) | Privacy policy and a ready-to-host web page |
| [data-safety.md](data-safety.md) | Data safety form answers |
| [content-rating.md](content-rating.md) | IARC questionnaire answers |
| [scripture-attribution.md](scripture-attribution.md) | Bible translation copyright notices |
| [assets](assets/README.md) | Store graphics requirements |
| [scripts/check_listing.py](scripts/check_listing.py) | Checks store text character limits |

## Store listing character counts

Run `python3 scripts/check_listing.py` after editing the listing. Counts exclude the final line break in each file.

| Field | Count | Limit |
| --- | --- | --- |
| Title: **365 Dots: Daily Bible Verse** | 27 | 30 |
| Short description | 73 | 80 |
| Full description | 2471 | 4000 |
| Release notes | 180 | 500 |

Alternate titles:

- 365 Dots 2027: Bible Verse (26/30)
- 365 Dots: Daily Christian App (29/30)
- 365 Dots: KJV NKJV NIV Bible (28/30)

The installed app's name remains **365 Dots** regardless of the store title.

## Publishing a new app

Open [Google Play Console](https://play.google.com/console) with Chris Gold's business developer account. Menu names in Play Console change occasionally; use the search box at the top if a menu has moved.

### 1. Create the app

- [ ] Click **Create app**.
- [ ] **App name:** `365 Dots: Daily Bible Verse`, or one of the alternate titles above.
- [ ] **Default language:** English (United States) – en-US.
- [ ] **App or game:** App.
- [ ] **Free or paid:** **Free**. A free app cannot later be changed to a paid app.
- [ ] Accept the Developer Program Policies and US export laws declarations, then create the app.
- [ ] Confirm the business account's verification is complete if the console asks for it.

### 2. Download the release build

- [ ] Download `365-dots-2027-release.aab` from the [v2027.1.0 release](https://github.com/AshThunder/365-dots-playstore/releases/tag/v2027.1.0).
- [ ] Upload the **AAB** to Google Play. The APK in the same release is for installing directly on a phone.

### 3. Upload to internal testing and set up Play App Signing

The upload key and its passwords are stored privately on Chris's assistant's computer at `/workspace/dots2027-release/keys/`. **Never commit or upload anything from that folder**, and **never lose it**. Keep a separate secure backup of the key and its passwords. Every update must be signed with this same upload key. The `.gitignore` file blocks common key and credential files, but still check `git status` before every commit.

The AAB from v2027.1.0 is signed by a certificate with this SHA-256 fingerprint, which you can compare with the upload key shown in Play Console:

`08:B5:D6:47:7F:A3:A0:95:8C:41:49:6A:6D:85:EC:AF:F1:C0:9D:25:2A:CB:FE:BC:17:BC:38:ED:9D:6B:26:65`

- [ ] Go to **Test and release > Testing > Internal testing**.
- [ ] On the **Testers** tab, create an email list, add your own Google account and any other testers, and save.
- [ ] On the **Releases** tab, choose **Create new release**.
- [ ] When asked about app integrity, use **Play App Signing**. The simplest option is to let Google generate and manage the app signing key. The key used to sign the uploaded AAB becomes the **upload key**, which Google uses to verify that uploads come from you. Google then signs the APKs delivered to users with the app signing key.
- [ ] Upload `365-dots-2027-release.aab`. The first uploaded bundle fixes the package name permanently; confirm it is `com.chrisgold.dots365`.
- [ ] Release name: `1 (2027.1.0)`.
- [ ] Release notes: keep the `<en-US>` tags and paste the contents of [release-notes.txt](store-listing/en-US/release-notes.txt) between them.
- [ ] Save, review and roll out to internal testing.
- [ ] Open the tester opt-in link on your phone, join, and install 365 Dots from Google Play.

If 365 Dots is already installed directly from the APK, Google Play may refuse to install over it because Play App Signing normally uses a different signing key. Export a JSON backup first, then uninstall the directly installed copy and install from Google Play.

Test the year grid in both views, all three Bible translations, notes, sharing, widgets, the daily notification and both themes.

### 4. Complete App content

Open **Policy and programs > App content** (also shown on the app Dashboard).

| Section | What to enter |
| --- | --- |
| Privacy policy | **TODO: public privacy policy URL**. The URL must be publicly accessible without signing in. |
| Ads | **No**, the app does not contain ads. |
| Advertising ID | **No**, if asked. |
| App access | **All functionality is available without special access.** No login or test account is needed. |
| Content ratings | Category **Reference, News, or Educational**. The app is a religious reference app with devotional Bible verses and no violent imagery, sexual content, profanity, drugs or gambling. There is no user interaction or internet access. Follow [content-rating.md](content-rating.md), which also notes the crucifixion references in some verses. |
| Target audience and content | **Recommended: 13–15, 16–17, and 18 and over.** Alternatively, choose **18 and over** only. |
| News app | **No**. |
| Data safety | **No data collected or shared.** Follow [data-safety.md](data-safety.md). |
| Government apps | **No**. |
| Financial features | **My app doesn't provide any financial features.** |
| Health | **My app does not have any health features.** |
| Other declarations | Answer only those that appear in your console, based on the app's actual behavior. |

**Target audience tradeoff:** Choosing 13+ or 18+ avoids the additional obligations of Google Play's Families policy, which applies when an app targets children (under 13). Choosing 18 and over gives the clearest separation from children's content but narrows the declared audience. Choosing 13 and over keeps teenagers included. A minimum audience declaration does not necessarily stop younger users from downloading the app; the content rating and store settings also affect visibility. Choose to include children only if you intend the app for them and are prepared to follow the [Families policy](https://support.google.com/googleplay/android-developer/answer/9893335?hl=en). If you change this choice, update the Children section in both privacy policy files.

**Permissions:** The release declares `POST_NOTIFICATIONS`, `SCHEDULE_EXACT_ALARM`, `RECEIVE_BOOT_COMPLETED`, `VIBRATE` and `WAKE_LOCK`, plus an internal AndroidX permission. These support the daily reminder, rescheduling it after a restart, and updating the app's local features. If Play Console asks about exact alarms, explain that they deliver the daily verse notification at the time the user chooses.

### 5. Testing requirements

Chris Gold uses a business developer account and has previously published without needing closed testing. Google's requirement to run a closed test (generally 12 testers for 14 days) applies to certain personal developer accounts created after November 13, 2023. Follow the Dashboard: if it shows an additional testing requirement, complete it before applying for production access.

### 6. Create the store listing

- [ ] Open **Grow users > Store presence > Main store listing**.
- [ ] Copy the app name, short description and full description from [store-listing/en-US](store-listing/en-US/). The text files are plain text; copy their contents only.
- [ ] Upload the app icon, feature graphic and phone screenshots from [assets](assets/README.md).
- [ ] In **Store settings**, set the category and tags from [category-and-tags.md](store-listing/category-and-tags.md).
- [ ] Set the contact email to **TODO: contact email**. Phone and website are optional.
- [ ] Confirm the screenshots show the same features as the uploaded build, including the option to share images without dots.
- [ ] Save.

### 7. Countries and pricing

- [ ] Go to **Test and release > Production > Countries / regions**.
- [ ] Add the countries where the app should be available. All available countries is a reasonable choice for an English-language devotional app; Nigeria and other English-speaking countries are the main audience.
- [ ] If the console asks whether to automatically add new countries, choose based on your preference.
- [ ] Check that the app is **Free**. Do not create subscriptions or in-app products.
- [ ] Trader status: if Google asks whether you distribute to the European Economic Area or the UK as a trader, answer according to your business account details.

### 8. Publish to production

- [ ] Turn on **Managed publishing** under **Publishing overview** if you want to control the exact moment the app goes live, for example on January 1, 2027.
- [ ] Go to **Internal testing**, open the tested release and promote it to **Production**. Promoting reuses the same bundle. If you upload a new bundle instead, it needs a higher version code.
- [ ] Alternatively, create a new production release and select the existing bundle from the library.
- [ ] For a first release, use a full rollout unless you want to start with a smaller percentage.
- [ ] Resolve all errors and review any warnings.
- [ ] Send the changes for review from **Publishing overview**.
- [ ] If managed publishing is on, click **Publish** after approval.

### 9. Review timeline

- Internal testing releases are often available within minutes or hours. The first release of a new app can take longer.
- Google says some apps may be subject to extended reviews, which can take up to **7 days or longer** in exceptional cases. Many updates are approved sooner.
- Submit several days before the planned launch date and check the Play Console inbox and email regularly.
- If rejected, read the reason in Play Console, fix the issue, and resubmit. If the fix requires a new build, increment the version code.

## Shipping updates

- [ ] Make and test the change in the Android project.
- [ ] In the app module's Gradle file, keep `applicationId = "com.chrisgold.dots365"` and increase `versionCode` to a number higher than every previously uploaded build. The first build is `1`, so the next is `2`.
- [ ] Update `versionName` to the version users should see, for example `2027.1.1`.
- [ ] Build a signed release AAB with the **same upload key** from `/workspace/dots2027-release/keys/`.
- [ ] Upload it to internal testing and install it from Google Play as an update over the previous version. Check that existing notes and progress remain.
- [ ] Promote to production, optionally using a staged rollout such as 10–20%, and add release notes of up to 500 characters.
- [ ] Update the listing, screenshots, privacy policy and declarations if the release changes what they describe.
- [ ] Create a new GitHub Release in this repository and attach the AAB and APK. Do not commit binaries or keys.
- [ ] Watch Android vitals in Play Console for crashes and ANRs after rollout.

If the upload key is lost or exposed, request an upload key reset in Play Console under app integrity / Play App Signing. With Play App Signing, Google keeps the app signing key, so users can still receive updates after the reset.

## Reference links

- [Create and set up your app](https://support.google.com/googleplay/android-developer/answer/9859152?hl=en)
- [Prepare and roll out a release](https://support.google.com/googleplay/android-developer/answer/9859348?hl=en)
- [Use Play App Signing](https://support.google.com/googleplay/android-developer/answer/9842756?hl=en)
- [Prepare your app for review](https://support.google.com/googleplay/android-developer/answer/9859455?hl=en)
