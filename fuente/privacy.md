# Privacy policy of Revia

Last changed on December 31, 2026.

This policy explains which data Revia, the app to review and design interfaces on Android, Windows, Linux, and macOS, processes, and what happens to it. It follows Regulation (EU) 2016/679 (GDPR) and the Spanish Organic Law 3/2018 (LOPDGDD).

<section class="sum" markdown="1">
## At a glance

- **Do I have to create an account?** No. Revia doesn't have accounts of its own.
- **Where are my projects?** On your device. The developer doesn't receive them.
- **Are there ads?** No, and your data isn't sold.
- **What does the developer receive?** What you write to them and, only if you accept them, crash reports. Also, if you connect GitHub, they can look up there which accounts have installed the connection of Revia.
- **Does anything else leave the device?** Your projects, only if you use a feature that needs it: GitHub, Nextcloud, Drime, the AI, or the code agents. They go straight from your device to the service that you choose.
- **Is anything sent without my choosing it?** On Android, the Google component that reads the text of screen recordings sends Google technical usage data. It doesn't include the images or the text. Section 4 explains it.
</section>

## 1. Who is the controller of the data?

| | |
|---|---|
| **Controller** | Saúl Castellano Pacheco, developer of Revia (cpsauldev) |
| **Country** | Spain |
| **Email for privacy matters** | [hello@cpsaul.com](mailto:hello@cpsaul.com) |

There is no data protection officer, because it isn't mandatory in this case.

The developer is the controller of the data in section 2. With the features in section 3, your device talks directly to a service that you choose, and that service processes the data under its own policy.

## 2. Which data does the developer receive, what for, and for how long?

Revia doesn't send usage statistics to the developer.

### 2.1. Crash reports

They're off until you accept them. The app asks you once. Failures from before your permission aren't sent. When Revia closes because of an error or, on Android, also when it freezes, it sends:

- The type of error, in which part of the program it happened, and when.
- The version of Revia, the system, and its version.
- On Android, the manufacturer, brand, and model of the device, the type of processor, and the memory.
- A random number, different in each report.

They don't include the message of the error, your designs, screenshots, or texts, the names of your projects or repositories, your accounts, or an identifier of you or the device. Sentry receives them and keeps them on behalf of the developer. Your IP address reaches Sentry with the connection, but it isn't kept in the report.

- **Purpose**: to find and fix failures.
- **Legal basis**: your consent (Article 6(1)(a) of the GDPR). You can withdraw it whenever you want in Settings > Crash reports. The app stops sending them and deletes the ones that were waiting.
- **Retention**: each report is deleted after 90 days at most.

### 2.2. What you send

If you write to the developer, they receive your email address and what you tell them. On Android, the option "Diagnóstico de captura" keeps on the device the last 64 technical events of the recordings, with the model and the versions of Android and of the app, without images, audio, or comments. It's off until you turn it on, and it doesn't leave the device until you share it with whoever you choose.

- **Purpose**: to answer you and solve the problem.
- **Legal basis**: the legitimate interest in answering whoever writes (Article 6(1)(f) of the GDPR) and, if you exercise a right, the legal obligation to respond (Article 6(1)(c)).
- **Retention**: until your question is solved and one year after that at most, unless a law requires keeping it for longer.

### 2.3. The connection with GitHub

The connection with GitHub is an application that the developer registered on GitHub. That's why GitHub lets them look up which accounts have installed it, and whether it's for all their repositories or only some. Whoever registers an application like this could also, technically, ask GitHub for access to the authorized repositories. The developer doesn't do it, and doesn't copy that list or use it for anything else.

- **Purpose**: to make the connection work and keep it secure.
- **Legal basis**: providing the feature that you ask for (Article 6(1)(b) of the GDPR).
- **Retention**: the list is on GitHub, and your account leaves it when you uninstall the application there.

### 2.4. The website

The website of Revia has no cookies, forms, or statistics. It's hosted on GitHub Pages, and GitHub logs the IP address of its visitors for security, under its [privacy statement](https://docs.github.com/en/site-policy/privacy-policies/github-general-privacy-statement). The developer doesn't receive those addresses. The legal basis is the legitimate interest in offering the page securely (Article 6(1)(f) of the GDPR).

## 3. Which data goes to the services that you choose?

None of these features is on until you use it. With all of them, the service also receives your IP address. Not every version of Revia has every feature.

### 3.1. GitHub

You authorize the connection in the browser, and Revia doesn't see your password. You decide which repositories it can access. The app reads the list of those repositories and downloads the designs of the one that you choose. When you export or prepare a project, it uploads the files to that repository, in a commit with your account. They can include screenshots, marks, comments, transcripts and, if you select them, videos.

If the repository is public, anyone can see them. The app tells you before it uploads them. GitHub belongs to GitHub, Inc. (United States), and its [privacy statement](https://docs.github.com/en/site-policy/privacy-policies/github-general-privacy-statement) applies.

You can also type a token of yours instead of connecting the account. In that case, the app doesn't save it.

### 3.2. Backup and sync with Nextcloud

You choose the server. The app sends it your designs and your annotated screenshots, with their images, marks, and comments, and the name of the repository of the ones that come from GitHub. Everything, also the names, is encrypted on the device first. The key is saved on the server, encrypted with a password that you choose and that isn't sent. Screen recordings, settings, and accounts aren't included.

The server can see your user name, how many files there are, their size, and when they change. You sign in with the browser, and the app keeps a password made for that device, not yours. It only accepts servers with `https://`.

While the connection is active, the app syncs on its own: when you open it, after a change, every few minutes if it's open and, on Android, also in the background.

### 3.3. Backup and sync with Drime

It works like Nextcloud: it sends the same data, encrypted on the device first, and at the same times. The key is saved on Drime, encrypted with your password, which isn't sent.

Drime can see the data of your account, how many files there are, their size, and their dates. You sign in in the browser, and the app doesn't see your Drime password. It only has access to its own folder, and not to the rest of your files. It reads your email address to show it in the settings, and keeps it on the device.

Drime is a service of DRIME SAS (France), which hosts the files in the European Union. Its [privacy policy](https://drime.cloud/privacy-policy) applies.

### 3.4. Artificial intelligence

It proposes changes to a design and reviews a screenshot. When you use it with ChatGPT or with a server of yours, the app sends what you ask, the last messages of that conversation, and the texts, structure, and comments of the screen that you have open. It only sends the whole project or an image if you select it or add it.

- **ChatGPT**: OpenAI receives it. When you sign in, the app sends a random identifier of the installation, and keeps the identifier of your account and a permission that expires. OpenAI also asks you for permission to share your profile and email address, but the app doesn't keep them. The app asks OpenAI not to store the answers. Its [privacy policy](https://openai.com/policies/eu-privacy-policy) applies.
- **Your own server**: the server whose address you type receives it. The app doesn't save the token.
- **Local model** (only on Android): everything happens on the device.

The options to copy a text or save a request don't send anything: you take it to the AI that you want.

### 3.5. Code agents

You can send the approved changes of a design to a task of Claude Code, which Anthropic receives, or to your own Codex service. The app sends the layers, texts, and routes that have changed, without screenshots or comments, and you can see them before you send them. It keeps the address and the token of that connection on the device. For Claude Code, the [privacy policy of Anthropic](https://www.anthropic.com/legal/privacy) or the terms of your account apply.

### 3.6. Voice model

To turn your voice into text, the app downloads a Spanish model from Vosk once. The site that hosts it, [alphacephei.com](https://alphacephei.com/vosk/), receives your IP address and which file you ask for. After that it works without a connection.

## 4. Technical data that Google receives on Android

When you record the screen and when you review those recordings, Revia reads the text on it to measure it and recognize the controls. It does so with ML Kit, a component made by Google. The reading happens on the device: neither the images nor the text are sent to Google.

ML Kit does send it technical data: the model of the device and the version of Android, the name and version of the app, an identifier of the installation that isn't intended to identify you, the performance, the size and format of what it processes, and the errors. Google uses it to measure and improve ML Kit and to detect abuse, as [its documentation explains](https://developers.google.com/ml-kit/android-data-disclosure). The developer doesn't receive it.

- **Purpose**: to offer the reading of text on the device.
- **Legal basis**: the legitimate interest in that feature being reliable (Article 6(1)(f) of the GDPR). You can object.
- **How to avoid it**: don't use screen recording. The rest of the app doesn't need it. The versions for Windows, Linux, and macOS don't include ML Kit.

The [privacy policy of Google](https://policies.google.com/privacy?hl=en) applies.

## 5. What stays on your device?

The designs, screenshots, marks, comments, recordings, transcripts, settings, and sessions are kept in the folder of the app. On Android it's private, and other apps can't access it. Revia isn't included in the backups of Android. If you export or share something, it goes where you choose.

**Your voice.** It's turned into text on the device. Only the text is kept, not the audio.

**The screen.** When you record it, the app keeps the video, images of it, what you point at, and what you say, as text. Private information can appear, such as notifications. To avoid it, choose to record a single app when Android asks you.

On Android, the app uses these permissions:

- **Internet and network state**: for the features in sections 2, 3, and 4, and so that large projects wait for Wi-Fi.
- **Microphone**: only while you speak to annotate or record.
- **Recording the screen**: Android asks you every time.
- **Appearing on top of other apps**: to point at things in the app that you record.
- **Access to files**: optional. It shows you the `.revia` files of the device. Without it, you can choose them with the file picker of Android.
- **Running in the background**: to record, finish saving, and sync.

On Windows, Linux, and macOS, it only uses the microphone when you dictate.

## 6. Who is the data shared with?

The data that the developer receives isn't sold or handed over, unless the law requires it. [Sentry](https://sentry.io/privacy/) (Functional Software, Inc.) processes the crash reports on their behalf. The rest goes to the services in sections 3 and 4.

## 7. Are there international transfers?

The crash reports are kept in Germany. Sentry is a company in the United States, and could process them from there or from other countries. It relies on the EU-US Data Privacy Framework and on the standard contractual clauses of the European Commission, as [its document on transfers](https://sentry.io/astro-assets/trust/International-Data-Transfers-With-Sentry-2025-12-26.pdf) explains.

GitHub, OpenAI, Anthropic, Google, and the site of the voice model may process data outside the European Economic Area, mostly in the United States. Their policies explain the safeguards. If you use a Nextcloud or a server of your own, it depends on where it is.

## 8. What are your rights?

You can ask for access to your data, for its rectification or erasure, for the restriction of its processing, and for its portability, and you can object to processing based on legitimate interest. You can also withdraw your consent at any time, without affecting what was done before.

Write to [hello@cpsaul.com](mailto:hello@cpsaul.com). It's free, and you'll get an answer within one month. The crash reports have nothing that identifies you, so it may not be possible to know which one is yours.

If you think that your data isn't handled properly, you can complain to the [Spanish Data Protection Agency](https://www.aepd.es) or to the authority of your country.

For the data in a service of sections 3 and 4, contact that service.

## 9. How do you delete your data?

- **On Android**: delete the projects and the recordings in the app. Uninstalling it deletes everything that it keeps in its folder.
- **On Windows, Linux, and macOS**: the projects stay when you uninstall the app. To delete them, remove the folder `%LOCALAPPDATA%\Revia` on Windows, `~/Library/Application Support/Revia` on macOS, or `~/.local/share/revia` on Linux.
- **On Nextcloud and Drime**: a deleted project can be recovered for 30 days. After that, its contents are deleted from the cloud the next time that the app syncs, and a small encrypted file stays to tell your other devices. When you disconnect, the app deletes your access details and asks the service to remove the permission, but the files stay there. To delete everything, remove the folder of Revia in that service. If there was no connection when you disconnected, remove the permission there too.
- **On GitHub**: delete the files in the repository. Earlier commits can still have them. To remove the permission, uninstall the application and revoke its authorization in the settings of your GitHub account.
- **ChatGPT**: sign out in the app. The identifier of the installation stays on the device until you clear the data of the app or uninstall it. What OpenAI has is managed in the settings of your account.
- **In a code agent**: delete the connection in the app, and revoke the token in that service.
- **Crash reports**: they're deleted on their own within the time in section 2.1.

## 10. Is your data secure?

The connections are encrypted. On Android, the sessions and tokens are kept encrypted with the keystore of the system. On Windows, Linux, and macOS they're also kept encrypted, but the key is in another file of your user: a program that runs with your account could read it. The projects aren't encrypted on the device, only in the copy on Nextcloud and Drime.

No system is infallible. Lock your device and keep the password of the copy safe: the developer can't recover it.

## 11. Do you have to give data? And if you're a minor?

You don't have to. Without the data that a feature needs, only that feature stops working. Without the crash reports, the app works the same.

To accept the crash reports you have to be the age that the law of your country requires, which is 14 in Spain. If you're younger, your parent or guardian has to accept them. The services in section 3 have their own minimum ages.

The developer makes no automated decisions and does no profiling.

## 12. Links and changes

The app and this policy have links to other sites, which have their own policies. So does the site that you download the app from.

If this policy changes, the date at the top will change.
