# PhotoSort

> Flags blurry and badly exposed photos, groups similar shots, and tracks selections, so a photographer can narrow down a shoot in less time.

**Partner:** Bronx Photographer · **Partner's role:** Owner

**Team:** Aaron Recalde · **Course:** CMP 464/343 Product 2 · **Last updated:** December 18, 2026

**Live demo:** See the [Demo section](#9-demo)

---
## 1. About the Partner



He is a photographer who provides photography services to clients. His customers are individuals who book photoshoots and purchase packages that include a specific number of edited photographs. He is trying to improve his photography workflow by making it easier and faster to review, organize, and select RAW photos after each photoshoot. He wants to reduce the time spent manually reviewing hundreds of pictures, tracking selections, and preparing photos for editing so he can work more efficiently and provide a better experience for his clients.

---
## 2. Discovery Log


### Conversation #1 · 11/11/26 · in person · with owner
- **Their goals:** Reduce the time it takes to review and organize hundreds of RAW photos, make selecting the best photographs easier, and keep track of selected photos without having to manually count them. He wants to improve his overall workflow between taking pictures, editing, and delivering them to clients. Ultimately, he wants to spend less time on repetitive tasks and more time focusing on photography.
- **How the work happens today:** He takes hundreds of RAW photos during client photoshoots and transfers them from his camera's SD card to his computer. He then imports the photos into Lightroom, where he reviews them individually and uses stars, flags, or labels to mark his selections. After narrowing down the photographs that he wants to edit, he manually counts them to make sure he met the client's package requirements. He then typically edits a few more photographs than the package includes, applies watermarks to the edited pictures, and uploads the previews to an online gallery. Finally, he allows clients to select their final photographs based on the package they purchased.
- **Pain points** (how often · what it costs): One of the biggest challenges is the time it takes to review hundreds of RAW photos after client photoshoots. Keeping track of selected and unselected photographs can become confusing, especially when comparing similar shots and trying to narrow down the best pictures. He also has to manually count his selections to make sure he meets each client's package requirements. These repetitive tasks add extra time and effort before he can even begin editing. Overall, the biggest costs are time, productivity, and efficiency.
- **Tools they use now:** Digital camera, SD card, MacBook, Adobe Lightroom for reviewing, rating, flagging, and editing photos, and an online client gallery for sharing watermarked previews and collecting client selections.
- **What they've tried / wish existed:** He currently uses Lightroom's rating and labeling features to organize and select his photographs. However, he still has to manually review pictures, compare similar shots, and count his selections. He wishes there was a tool specifically designed to help photographers automatically identify blurry or potentially unusable photographs, detect duplicates and nearly identical pictures, and group similar shots together for easier comparison. He would also like the tool to track the number of selected photos based on each client's package and organize the final selections so they can easily be transferred into Lightroom for editing.
- **Best quote:** "I take so many RAW photos for clients that when it's time to edit the final ones, it gets difficult organizing pictures and keeping track of how many I need based on the package they selected."

---
## 3. Workflow Map (today)

🔴 slow · 🔁 repetitive · ❌ error-prone · 🕳️ falls through the cracks.

```mermaid
flowchart TD
  A["Photoshoot: Capture<br/>hundreds of RAW photos"] --> B["Transfer photos from<br/>SD card to computer"]
  B --> C["Lightroom: Import<br/>RAW photos"]
  C --> D["Review photos individually 🔴"]
  D --> E["Identify blurry, poorly exposed<br/>and similar photos ❌"]
  E --> F["Use ratings, flags and<br/>labels to mark selections 🔁"]
  F --> G["Narrow down photos<br/>for editing 🔴"]
  G --> H["Manually count selected photos<br/>to meet package requirements 🔁❌"]
  H --> I["Edit more photos<br/>than the package includes"]
  I --> J["Apply watermarks<br/>to edited photos 🔁"]
  J --> K["Upload previews to<br/>online client gallery"]
  K --> L["Client reviews and selects photos<br/>included in their package"]
  L --> M["Final client selections<br/>are confirmed"]
```



---
## 4. Problem Statement

When my partner finishes a client photoshoot and begins reviewing hundreds of RAW photos, he struggles to organize the pictures, identify the best shots, keep track of selections, and count how many photos he needs to edit. This costs additional time, productivity, and effort because he has to review and compare photographs individually. This happens because he takes a large number of similar photographs and has to manually identify which ones are worth keeping and editing. Right now he uses Lightroom's ratings, flags, and labels to organize his pictures and manually count his selections, but this process is still time-consuming and makes it difficult to keep track of everything efficiently.

They’ll know this is solved when: he can review and organize all RAW photos more efficiently, easily identify the best photographs, keep track of his selections, and know exactly how many photos he’s selected for each client's package without manually counting them.

---
## **5. Existing vs Desired Solutions**

| Area                | Today (existing)                                                    | Desired                                                                        | Gap                                                             |
| ------------------- | ------------------------------------------------------------------- | ------------------------------------------------------------------------------ | --------------------------------------------------------------- |
| Photo reviewing     | Manually review hundreds of RAW photos in Lightroom.                | Quickly identify potentially blurry, unusable, or duplicate photos.            | Reviewing photos individually takes too much time.              |
| Photo organization  | Use Lightroom ratings, flags, and labels to organize selections.    | Have similar photographs grouped together and organized for easier comparison. | Organizing and comparing photos requires manual effort.         |
| Photo selection     | Manually narrow down hundreds of photos to find the best ones.      | Easily compare similar shots and select the strongest photographs.             | Choosing the best pictures can be time-consuming.               |
| Selection tracking  | Manually count selected photos to meet client package requirements. | Automatically keep track of selections and show how many more are needed.      | Manual counting takes additional time and can lead to mistakes. |
| Editing preparation | Manually organize selected photos before editing.                   | Have selected photographs organized and ready to transfer into Lightroom.      | Extra steps slow down the transition into editing.              |

**Solution type:**  A mix of using an existing tool and building a custom one.

My partner would like to continue using Lightroom, as it already provides the editing and photo organization features he needs. However, he would like to improve the workflow before editing by reducing repetitive tasks such as reviewing hundreds of photos, identifying duplicates, comparing similar shots, and manually counting selections. A custom application could work alongside Lightroom to help organize photographs, identify potentially unusable images, group similar shots, and track selections based on each client's package.

This approach aligns with my partner's needs because he does not want to replace his existing editing process. Instead, his goal is to make it faster, easier, and more organized.

---
## 6. Features & Benefits

| Feature (what it does) | Benefit for the partner | MVP or Later? |
| --- | --- | --- |
| Analyze photos for sharpness and exposure, and save the results in a `report.csv` | Helps identify blurry, too-dark, and too-bright photos without manually reviewing every image, in a file he can open in Excel | **MVP** |
| Group similar and near-duplicate photos together | Makes it easier to compare similar shots and choose the best one | **MVP** |
| Track photo selections against a customizable editing target. | Helps the photographer keep track of how many photos he has selected for editing and how many more he wants to prepare | **MVP** |
| Generate a shortlist folder with the recommended photos copied in | Gives him an organized folder of selected photos to start editing from | Later |
| Detect closed eyes and facial expressions | Helps identify photos that may look technically good but aren't suitable selections | Later |
| Simple drag-and-drop interface | Makes the application easier to use without relying on the command line | Later |


**MVP (3 features):**
- Sharpness and exposure analysis with a `report.csv`.
- Similar and duplicate photo grouping.
- Selection tracking against a target number.

**Later:**
- Shortlist folder.
- Closed-eye and facial expression detection.
- Drag-and-drop interface.
- Read RAW files directly (the first version works on JPEG copies).

**Not doing:**
- Editing photos.
- Automatically moving, renaming, or deleting original photos.
- Uploading client photos to the cloud.
- Replacing the existing client gallery.

---
## 7. Tech Stack & Architecture

### Surface
- **Surface:** Desktop tool that runs locally on his MacBook. The MVP is run from a simple command-line script, with a windowed Mac app as the planned next step.
- **Why:** His RAW photos are stored on his computer and he already edits in Lightroom there. Client photos are private, so the tool analyzes them on his machine and nothing is uploaded to the cloud. It works alongside Lightroom rather than replacing it. The first version is tested on JPEGs and RAW support comes later.

### Stack
| Piece | Choice | Why |
|---|---|---|
| Front end / interface | Command-line script (MVP); native Mac window (later) | Fastest to build and test; a window is easier for a non-programmer but takes longer |
| Back end / logic | Python | Strong image libraries and short, readable code |
| Image analysis | OpenCV + NumPy | Measures sharpness and exposure, and creates fingerprints to find similar photos |
| Data | report.csv | Opens in Excel or Numbers, no database needed |
| Outside services / APIs | None | Keeps client photos private and costs nothing |
| Hosting / where it runs | His MacBook | Photos stay local, no accounts or fees |

### Architecture
Trigger → logic → action.


```mermaid
flowchart LR
  T["Trigger: photographer runs tool"] --> L["Logic: read photos, resize images, score sharpness and exposure, group similar photos"]
  L --> D[("Data: report.csv")]
  L --> A["Action: compare selections to package limit and show how many more photos are needed"]
```

**How it works:**
1. The tool reads every photo in a folder and shrinks each to the same size, so they're judged fairly.
2. It scores each photo for sharpness (blurry photos have soft edges) and exposure (the share of almost-black and almost-white pixels).
3. It groups photos that look nearly the same, so he can compare similar shots together.
4. It writes the results to report.csv.
5. Given the client's package size, it counts the selected photos and shows how many more are needed.

**Safety:** the tool only reads photos. It never moves, renames, edits or deletes the originals.

---
## 8. Solution Brief (for your partner)

**The problem we heard:** "I take so many RAW photos for clients that when it's time to edit the final ones, it gets difficult organizing pictures and keeping track of how many I need based on the package they selected." After a shoot, going through hundreds of photos, comparing similar shots, spotting blurry ones and counting your selections is slow and repetitive.

**What we're building:** A small tool that runs on your MacBook and helps you sort through a shoot before you start editing in Lightroom. You point it at a folder of photos. It checks each one for sharpness and exposure, groups photos that look almost the same, and gives you a report you can open in Excel or Numbers. In this first version it works on JPEG copies of your photos. Support for RAW files is planned.

**How it will help:**
- **Save time:** the tool does the first pass of finding blurry and badly exposed photos, so you don't have to check every one by eye.
- **Easier comparing:** similar shots are grouped together, so you can pick the best of each group faster.
- **Fewer counting mistakes:** you give the tool a target number, such as the client's package size, and it counts your selected photos and tells you how many more you need.

**What you'll need to do:**
1. Open Terminal and run the tool with a short command, giving it the shoot folder and your target number of photos.
2. Look through the report and the grouped photos.
3. Copy the photos you choose into a folder called "selected." Run the tool again, and it tells you "X of N selected, M more needed."

**What it won't do (yet):**
- Read RAW files directly.
- Edit or enhance photos.
- Decide for you which photos are the best. You make the final choice.
- Detect closed eyes or facial expressions.
- Send selected photos into Lightroom for you.
- Replace Lightroom or your existing client gallery.
- Move, rename or delete your original photos. It only reads them.
- Upload your photos to the internet or the cloud.
- Provide a window with buttons in the first version. It runs from Terminal for now.

---
## 9. Demo

https://github.com/user-attachments/assets/f8eb1080-1845-4423-8477-9dc959cadd0c

Demo run on generated test photos (no client photos): the tool analyzes 11 photos, writes the report, and counts selections against a target of 5.

---
## 10. Partner Feedback

**Date and format:** December 4, 2026, in person.

- "It seems useful in the long run, it can only work on JPEG and PNG files but if it was expanded to support RAW photo formats, it'll be more useful for organization directly after a photoshoot."
- "The csv report is helpful because it provides a good detail of sharpness, photos that look similar share the same group, and a suggestion of how to go about it. The Suggestion is my favorite part about it because it gives me an idea of what to check first, not knowing where to start can be overwhelming, so having a recommendation helps me break the process down into smaller steps and makes reviewing hundreds of photos feel more manageable. It gives me a starting point instead of having to figure everything out on my own."

**What worked:** 
- The CSV report made it easier to understand the results of the photo analysis.
- Sharpness scores helped identify potentially blurry photographs.
- Similar photographs were placed in the same group, making comparisons easier.
- The suggestions were particularly helpful because they provided a starting point and helped understand what to review first.

**What didn't / was confusing:**
- The tool currently only supports JPEG and PNG files, not RAW photographs, which limits its usefulness for his actual photography workflow.


**What they'd want next:**
- RAW photo support


---
## 11. What We Learned

**Terminal and tools.** I got much more comfortable with Terminal. I set up a Python virtual environment, installed libraries with `pip`, ran a script with options, and used Git and GitHub to commit my work and push it to a repo.

**Python.** I learned more about Python by using it for a real project. I learned how to organize code into separate files and functions, work with libraries for processing images and numbers, read and write files, and run a program from the command line with options. I also learned how to test my code with sample data and fix errors when something didn't work.

**A photographer's workflow.** I didn't know how much work happens before editing begins: reviewing hundreds of RAW photos, comparing near-identical shots, marking selections, and counting them against each client's package. Talking with my partner showed me that the real problem is repetitive organizing, and that he wants to keep using Lightroom rather than replace it.

**Working with AI.** I used AI to plan the project, understand the image analysis, and debug problems. It wasn't always right on the first try. For example, my first Mermaid diagram didn't render because of hidden characters in the pasted text, and I had to fix the formatting myself.

**What I'd do differently.** I'd test on real photos from my partner earlier. His feedback, that the tool needs RAW support to be useful in his real workflow, is my next step.
